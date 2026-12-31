"""Keep the documented rules, example, input contract and code in step."""
import json
from pathlib import Path
import unittest

from aicf_reference.core import CATALOG, CEILINGS, DOMAINS, REQUIRED, decide

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class CatalogTest(unittest.TestCase):
    def test_contract(self):
        schema = read("schemas/review.schema.json")
        self.assertEqual(set(schema["required"]), REQUIRED)
        for name, expected in (("screen", 12), ("controls", 24), ("hard_stops", 11),
                               ("evidence", 6), ("ceilings", 10)):
            keys = {"evidence": DOMAINS, "ceilings": CEILINGS}.get(name, CATALOG.get(name))
            part = schema["properties"][name]
            self.assertEqual(len(keys), expected)
            self.assertEqual(set(part["required"]), set(keys))
            self.assertEqual(set(part["properties"]), set(keys))
            self.assertFalse(part["additionalProperties"])

    def test_catalog_matches_example_and_guide(self):
        sample = read("examples/review.json")
        guide = (ROOT / "docs/catalog.md").read_text(encoding="utf-8")
        for key, rule in CATALOG["screen"].items():
            self.assertIs(sample["screen"][key], rule["expected"])
            self.assertIn(rule["question"], guide)
        for category in ("controls", "hard_stops"):
            for key in CATALOG[category]:
                self.assertIn(f"| {key} |", guide)

    def test_precedence_preserves_findings(self):
        sample = read("examples/stop.json")
        sample["evidence"]["VI"] = ""
        sample["screen"]["Q8"] = None
        result = decide(sample)
        self.assertEqual(result["route"], "STOP")
        self.assertIn("HS-06", result["stop"])
        self.assertIn("evidence.VI", result["missing"])
        self.assertIn("Q8", result["expert"])
        self.assertFalse(result["authorized"])
