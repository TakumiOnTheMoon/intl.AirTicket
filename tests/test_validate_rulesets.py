import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import validate_rulesets  # noqa: E402
import export_rulesets  # noqa: E402
import generate_profiles  # noqa: E402


EOF_MARKER = "################## EOF ##################"
HEADER = (
    "# NAME: Test Ruleset\n"
    "# AUTHOR: Test Author\n"
    "# UPDATED: 2026-11-04\n"
)


class RulesetValidatorTests(unittest.TestCase):
    def validate_content(self, content: str) -> tuple[list[str], list[str], int, int]:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            rules_dir = root / "rules"
            rules_dir.mkdir(parents=True)
            (rules_dir / "test.list").write_text(content, encoding="utf-8")
            with (
                patch.object(validate_rulesets, "ROOT", root),
                patch.object(validate_rulesets, "RULES_DIR", rules_dir),
            ):
                return validate_rulesets.validate()

    def test_accepts_valid_domain_rules(self) -> None:
        errors, overlaps, ruleset_count, rule_count = self.validate_content(
            HEADER + "\nDOMAIN,login.example.com\nDOMAIN-SUFFIX,example.org\n\n" + EOF_MARKER + "\n"
        )

        self.assertEqual(errors, [])
        self.assertEqual(overlaps, [])
        self.assertEqual(ruleset_count, 1)
        self.assertEqual(rule_count, 2)

    def test_rejects_policy_fields_and_unsupported_rule_types(self) -> None:
        errors, _, _, _ = self.validate_content(
            HEADER
            + "\nDOMAIN-SUFFIX,example.com,PROXY\n"
            + "DOMAIN-KEYWORD,example\n"
            + EOF_MARKER
            + "\n"
        )

        self.assertTrue(any("requires exactly one domain" in error for error in errors))
        self.assertTrue(any("unsupported or policy-bearing" in error for error in errors))

    def test_rejects_case_insensitive_duplicate_domains(self) -> None:
        errors, _, _, _ = self.validate_content(
            HEADER
            + "\nDOMAIN-SUFFIX,Example.com\n"
            + "DOMAIN-SUFFIX,example.COM\n"
            + EOF_MARKER
            + "\n"
        )

        self.assertTrue(any("duplicate domain 'example.com'" in error for error in errors))

    def test_reports_exact_domain_covered_by_matching_suffix(self) -> None:
        errors, overlaps, _, _ = self.validate_content(
            HEADER
            + "\nDOMAIN-SUFFIX,bunq.com\n"
            + "DOMAIN,bunq.com\n"
            + EOF_MARKER
            + "\n"
        )

        self.assertEqual(errors, [])
        self.assertEqual(len(overlaps), 1)

    def test_reports_parent_suffix_coverage_for_review(self) -> None:
        errors, overlaps, _, _ = self.validate_content(
            HEADER
            + "\nDOMAIN-SUFFIX,example.com\n"
            + "DOMAIN,login.example.com\n"
            + EOF_MARKER
            + "\n"
        )

        self.assertEqual(errors, [])
        self.assertEqual(len(overlaps), 1)

    def test_rejects_invalid_metadata_order_and_footer(self) -> None:
        content = (
            "# AUTHOR: Test Author\n"
            "# NAME: Test Ruleset\n"
            "# UPDATED: 2026-11-04\n"
            "DOMAIN-SUFFIX,example.com\n"
            "################## EOF ##################\n"
        )
        content = content.replace(EOF_MARKER, "# EOF")

        errors, _, _, _ = self.validate_content(content)

        self.assertTrue(any("metadata order" in error for error in errors))
        self.assertTrue(any("expected one" in error and "footer" in error for error in errors))


class RulesetExportTests(unittest.TestCase):
    def test_clash_provider_keeps_policy_out_of_payload(self) -> None:
        source = ROOT / "rules" / "sample.list"
        content = HEADER + "\nDOMAIN-SUFFIX,example.com\n" + EOF_MARKER + "\n"

        output = export_rulesets.render_clash_provider(source, content)

        self.assertIn("payload:\n  - DOMAIN-SUFFIX,example.com\n", output)
        self.assertNotIn(",DIRECT", output)
        self.assertNotIn(",PROXY", output)

    def test_shadowrocket_export_preserves_canonical_rule_lines(self) -> None:
        source = ROOT / "rules" / "sample.list"
        content = HEADER + "\nDOMAIN,login.example.com\n" + EOF_MARKER + "\n"

        output = export_rulesets.render_shadowrocket(source, content)

        self.assertIn("DOMAIN,login.example.com\n", output)
        self.assertIn("GENERATED FROM: rules/sample.list", output)

    def test_legacy_raw_paths_are_generated_from_canonical_rules(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source_dir = root / "rules"
            source_dir.mkdir()
            source_path = source_dir / "sample.list"
            content = HEADER + "\nDOMAIN-SUFFIX,example.com\n" + EOF_MARKER + "\n"
            source_path.write_text(content, encoding="utf-8")

            with patch.dict(
                export_rulesets.LEGACY_RULESET_PATHS,
                {"OldName": "sample"},
                clear=True,
            ):
                expected = export_rulesets.expected_exports(
                    source_dir, root / "exports", root / "clients"
                )

            legacy_rules = root / "Surge" / "rules" / "OldName.list"
            legacy_shadowrocket = root / "exports" / "Shadowrocket" / "OldName.list"
            legacy_clash = root / "exports" / "Clash" / "OldName.yaml"
            self.assertIn("DEPRECATED", expected[legacy_rules])
            self.assertIn("rules/sample.list", expected[legacy_rules])
            self.assertEqual(
                export_rulesets.active_rules(expected[legacy_rules]),
                export_rulesets.active_rules(content),
            )
            self.assertIn("DOMAIN-SUFFIX,example.com", expected[legacy_shadowrocket])
            self.assertIn("payload:", expected[legacy_clash])

    def test_export_check_detects_missing_or_stale_files(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source_dir = root / "rules"
            source_dir.mkdir(parents=True)
            source_path = source_dir / "sample.list"
            source_path.write_text(
                HEADER + "\nDOMAIN-SUFFIX,example.com\n" + EOF_MARKER + "\n",
                encoding="utf-8",
            )
            output_dir = root / "exports"
            with patch.dict(
                export_rulesets.LEGACY_RULESET_PATHS,
                {"OldName": "sample"},
                clear=True,
            ):
                expected = export_rulesets.expected_exports(
                    source_dir, output_dir, root / "clients"
                )

                self.assertEqual(len(expected), 7)
                self.assertTrue(
                    export_rulesets.check_exports(
                        source_dir, output_dir, root / "clients"
                    )
                )
            for path, content in expected.items():
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
            with patch.dict(
                export_rulesets.LEGACY_RULESET_PATHS,
                {"OldName": "sample"},
                clear=True,
            ):
                self.assertEqual(
                    export_rulesets.check_exports(
                        source_dir, output_dir, root / "clients"
                    ),
                    [],
                )
            legacy_rules = root / "Surge" / "rules" / "OldName.list"
            legacy_rules.write_text("stale\n", encoding="utf-8")
            with patch.dict(
                export_rulesets.LEGACY_RULESET_PATHS,
                {"OldName": "sample"},
                clear=True,
            ):
                self.assertTrue(
                    export_rulesets.check_exports(
                        source_dir, output_dir, root / "clients"
                    )
                )


class ClientProfileTests(unittest.TestCase):
    def test_legacy_surge_profile_is_generated_from_canonical_profile(self) -> None:
        self.assertTrue(generate_profiles.check_profile())

    def test_mihomo_rule_set_references_have_providers_and_files(self) -> None:
        profile_path = ROOT / "clients" / "mihomo" / "Ticket.yaml"
        content = profile_path.read_text(encoding="utf-8")
        providers_block = content.split("\nrule-providers:\n", 1)[1].split(
            "\nrules:\n", 1
        )[0]
        provider_names = set(
            re.findall(r"^  ([a-z0-9-]+):$", providers_block, re.MULTILINE)
        )
        referenced_names = set(
            re.findall(r"^\s+- RULE-SET,([a-z0-9-]+),", content, re.MULTILINE)
        )

        self.assertEqual(referenced_names - provider_names, set())
        self.assertEqual(provider_names - referenced_names, set())
        client_providers = {}
        for entry in re.split(r"(?m)(?=^  [a-z0-9-]+:$)", providers_block):
            provider_match = re.match(r"^  ([a-z0-9-]+):\n", entry)
            file_match = re.search(
                r"^    url: https://raw\.githubusercontent\.com/"
                r"TakumiOnTheMoon/intl\.AirTicket/refs/heads/main/"
                r"clients/mihomo/rules/([a-z0-9-]+\.yaml)$",
                entry,
                re.MULTILINE,
            )
            if provider_match and file_match:
                client_providers[provider_match.group(1)] = file_match.group(1)

        self.assertEqual(len(client_providers), 8)
        self.assertLessEqual(set(client_providers), referenced_names)
        self.assertTrue(
            all(
                (ROOT / "clients" / "mihomo" / "rules" / name).is_file()
                for name in client_providers.values()
            )
        )

    def test_shadowrocket_profile_uses_generated_air_ticket_lists(self) -> None:
        profile_path = ROOT / "clients" / "shadowrocket" / "Ticket.conf"
        content = profile_path.read_text(encoding="utf-8")
        referenced = re.findall(
            r"raw\.githubusercontent\.com/TakumiOnTheMoon/intl\.AirTicket/"
            r"refs/heads/main/clients/shadowrocket/rules/([a-z0-9-]+\.list)",
            content,
        )

        self.assertEqual(len(referenced), 8)
        self.assertTrue(
            all(
                (ROOT / "clients" / "shadowrocket" / "rules" / name).is_file()
                for name in referenced
            )
        )


if __name__ == "__main__":
    unittest.main()
