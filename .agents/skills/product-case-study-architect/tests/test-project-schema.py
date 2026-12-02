#!/usr/bin/env python3
"""Tests for project-data schema conformance, repository inspection, ZIP handling, and asset collection."""

from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
FIXTURES = SKILL_ROOT / "tests" / "fixtures"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


inspect_mod = load_module("inspect_repository", SKILL_ROOT / "scripts" / "inspect-repository.py")
assets_mod = load_module("collect_assets", SKILL_ROOT / "scripts" / "collect-assets.py")
validate_mod = load_module("validate_case_study", SKILL_ROOT / "scripts" / "validate-case-study.py")


class TestProjectSchemaAndDiscovery(unittest.TestCase):
    def test_all_four_project_data_files_match_schema_and_evidence(self):
        p_schema = json.loads((SKILL_ROOT / "schemas" / "project-data.schema.json").read_text(encoding="utf-8"))
        for scenario in ["mobile-app", "saas-dashboard", "marketing-website", "design-system"]:
            p_path = FIXTURES / scenario / "project-data.json"
            e_path = FIXTURES / scenario / "evidence-register.json"
            p_data = json.loads(p_path.read_text(encoding="utf-8"))
            e_data = json.loads(e_path.read_text(encoding="utf-8"))

            errs = validate_mod.validate_against_schema(p_data, p_schema, f"${scenario}")
            self.assertEqual(errs, [], f"Schema errors for {scenario}: {errs}")
            c_errs, _ = validate_mod.check_cross_references(p_data, e_data)
            self.assertEqual(c_errs, [], f"Cross-ref errors for {scenario}: {c_errs}")

    def test_inspect_repository_across_all_four_scenarios(self):
        # 1. Mobile App
        mob = inspect_mod.inspect_repository(FIXTURES / "mobile-app")
        self.assertIn("React Native / Expo", mob["tech_stack"])
        self.assertTrue(any(s["route"] == "/schedule" for s in mob["screens_and_routes"]))
        self.assertTrue(mob["ux_states_and_accessibility"]["state_coverage"]["loading"])

        # 2. SaaS Dashboard
        saas = inspect_mod.inspect_repository(FIXTURES / "saas-dashboard")
        self.assertIn("Next.js", saas["tech_stack"])
        self.assertIn("Tailwind CSS", saas["tech_stack"])
        self.assertTrue(any(s["route"] == "/approvals" for s in saas["screens_and_routes"]))
        self.assertIn("approver", saas["backend_and_roles"]["role_signals"])
        self.assertIn("Invoice", saas["backend_and_roles"]["data_models"])

        # 3. Marketing Website
        web = inspect_mod.inspect_repository(FIXTURES / "marketing-website")
        self.assertIn("Astro", web["tech_stack"])
        self.assertIn("--bg-paper", web["design_tokens"]["css_custom_properties"])
        self.assertIn("#595959", [c["hex"] for c in web["design_tokens"]["top_hex_colors"]])

        # 4. Design System
        ds = inspect_mod.inspect_repository(FIXTURES / "design-system")
        self.assertIn("Storybook", ds["tech_stack"])
        self.assertIn("tokens/tokens.json", ds["design_tokens"]["token_files"])
        self.assertTrue(any(c["name"] == "Button" for c in ds["components"]))
        self.assertGreaterEqual(ds["ux_states_and_accessibility"]["accessibility_signals"]["aria_attributes"], 3)

    def test_collect_assets_dimensions_and_classification(self):
        mob_inv = assets_mod.collect_assets(FIXTURES / "mobile-app")
        self.assertEqual(mob_inv["total_assets"], 2)
        by_path = {a["path"]: a for a in mob_inv["assets"]}
        self.assertEqual(by_path["assets/screens/home-screen.png"]["width"], 375)
        self.assertEqual(by_path["assets/screens/home-screen.png"]["height"], 812)
        self.assertEqual(by_path["assets/screens/home-screen.png"]["asset_type"], "product_screen")
        self.assertEqual(by_path["assets/diagrams/careloop-flow.svg"]["asset_type"], "diagram")
        self.assertEqual(by_path["assets/diagrams/careloop-flow.svg"]["width"], 800)

        web_inv = assets_mod.collect_assets(FIXTURES / "marketing-website")
        web_paths = {a["path"]: a for a in web_inv["assets"]}
        self.assertTrue(web_paths["public/images/hero-mockup.png"]["is_mockup"])
        self.assertFalse(web_paths["public/images/mobile-collection.png"]["is_mockup"])

    def test_zip_archive_inspection_and_asset_collection(self):
        src = FIXTURES / "design-system"
        with tempfile.TemporaryDirectory() as tmp:
            zip_path = Path(tmp) / "design-system.zip"
            with zipfile.ZipFile(zip_path, "w") as zf:
                for p in src.rglob("*"):
                    if p.is_file():
                        zf.write(p, f"design-system/{p.relative_to(src).as_posix()}")
            summary = inspect_mod.inspect_repository(zip_path)
            inv = assets_mod.collect_assets(zip_path)
            self.assertIn("Storybook", summary["tech_stack"])
            self.assertEqual(inv["total_assets"], 1)
            self.assertEqual(inv["assets"][0]["width"], 880)


if __name__ == "__main__":
    unittest.main()
