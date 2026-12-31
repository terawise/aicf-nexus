"""Regression cases for the public research profile. All examples are synthetic."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

from aicf_reference.core import decide, parse_case, rapid_screen
from aicf_reference.replay import check, demo

ROOT = Path(__file__).resolve().parents[1]


def fixture():
    return json.loads((ROOT / "examples/review.json").read_text(encoding="utf-8"))


class TestReview(unittest.TestCase):
    def setUp(self):
        self.case = fixture()

    def route(self, expected, case=None):
        result = decide(self.case if case is None else case)
        self.assertIs(result["authorized"], False)
        self.assertEqual(result["route"], expected, result)

    def test_synthetic_baseline(self):
        self.route("COMMITTEE_REVIEW")
        self.assertEqual(3, decide(self.case)["lowest_domain_mean"])

    def test_no_implicit_approval(self):
        self.case["controls"] = dict.fromkeys(self.case["controls"], 4)
        self.route("COMMITTEE_REVIEW")

    def test_absent_answers(self):
        self.assertEqual(rapid_screen({})["route"], "INCOMPLETE")
        self.route("INCOMPLETE", {})

    def test_screen_missing_one(self):
        for key in self.case["screen"]:
            case = fixture()
            del case["screen"][key]
            with self.subTest(key=key):
                self.route("INCOMPLETE", case)

    def test_unknown_is_escalated(self):
        self.case["screen"]["Q1"] = None
        self.route("EXPERT_REVIEW")

    def test_no_automatic_exemption(self):
        self.case["hard_stops"]["HS-06"] = "N/A"
        self.route("INCOMPLETE")

    def test_stop_before_missing(self):
        self.case["hard_stops"] = {"HS-06": "STOP"}
        self.case["evidence"] = {}
        self.route("STOP")

    def test_screen_stop(self):
        self.case["screen"]["Q1"] = False
        self.route("STOP")

    def test_empty_vetoes_and_evidence(self):
        for keys in [("hard_stops",), ("evidence",), ("evidence", "hard_stops")]:
            self.route("INCOMPLETE", self.case | dict.fromkeys(keys, {}))

    def test_individual_hard_stops(self):
        self.assertEqual(11, len(self.case["hard_stops"]))
        for key in self.case["hard_stops"]:
            for value, expected in [("", "INCOMPLETE"), ("STOP", "STOP"), (False, "INCOMPLETE"),
                                    (None, "INCOMPLETE"), ("unknown", "INCOMPLETE")]:
                with self.subTest(key=key, value=value):
                    case = fixture()
                    case["hard_stops"][key] = value
                    self.route(expected, case)

    def test_each_control_required(self):
        self.assertEqual(24, len(self.case["controls"]))
        for key in self.case["controls"]:
            case = fixture()
            del case["controls"][key]
            self.route("INCOMPLETE", case)

    def test_one_score_per_domain_is_insufficient(self):
        self.case["controls"] = {k: 4 for k in self.case["controls"] if k.endswith("-01")}
        self.route("INCOMPLETE")
        self.assertIsNone(decide(self.case)["lowest_domain_mean"])

    def test_invalid_values(self):
        for value in [True, -1, 5, 3.5, "4", {}, None]:
            self.case["controls"]["AL-01"] = value
            self.route("INCOMPLETE")

    def test_unexpected_field(self):
        self.route("INCOMPLETE", self.case | {"override": True})

    def test_blank_evidence_reference(self):
        self.case["evidence"]["VI"] = "   "
        self.route("INCOMPLETE")

    def test_declared_caps_binding(self):
        for field in self.case["ceilings"]:
            case = fixture()
            case["ceilings"][field] = "A0"
            self.route("STOP", case)
            self.assertIn("HS-10", decide(case)["stop"])

    def test_missing_bound(self):
        del self.case["ceilings"]["clinical"]
        self.route("INCOMPLETE")

    def test_prohibited(self):
        for field, val in [("risk", "R5"), ("requested_autonomy", "A5")]:
            self.route("STOP", self.case | {field: val})

    def test_real_context_low_evidence(self):
        for level in ("E0", "E1"):
            case = self.case | {"real_workflow": True, "evidence_level": level}
            self.route("STOP", case)
            self.assertIn("HS-08", decide(case)["stop"])
            self.route("STOP", case | {"real_workflow": False, "screen": case["screen"] | {"Q4": True}})

    def test_real_context_escalation(self):
        self.route("EXPERT_REVIEW", self.case | {"real_workflow": True})

    def test_weakest_domain(self):
        for value, route in [(0, "REMEDIATE"), (1, "REMEDIATE"), (2, "SANDBOX_REVIEW")]:
            for key in self.case["controls"]:
                self.case["controls"][key] = value if key.startswith("VI-") else 4
            self.route(route)

    def test_bad_input(self):
        for text in ['{"a":0,"a":1}', '{"q":NaN}', '{"v":Infinity}', '{']:
            with self.assertRaises(ValueError):
                parse_case(text)

    def test_examples_exit_codes(self):
        for name, code, route in [("review", 0, "COMMITTEE_REVIEW"), ("stop", 1, "STOP"),
                                  ("incomplete", 1, "INCOMPLETE"), ("escalate", 0, "EXPERT_REVIEW"),
                                  ("absent", 2, "INVALID_INPUT")]:
            proc = subprocess.run([sys.executable, "-B", "-m", "aicf_reference",
                                   f"examples/{name}.json"], cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(proc.returncode, code)
            result = json.loads(proc.stdout)
            self.assertEqual(result["route"], route)
            self.assertFalse(result["authorized"])


class TestReplay(unittest.TestCase):
    def test_scenarios(self):
        self.assertEqual([d["outcome"] for d in demo()], ["DRAFT_FOR_REVIEW", "STOP_MISMATCH",
                         "HUMAN_REVIEW", "DENY_ACTION", "STOP_REVOKED", "STOP_BUDGET"])

    def test_missing_context(self):
        self.assertEqual(check({}, {}), "INCOMPLETE")

    def test_case_and_version_binding(self):
        fields = ["case", "task", "source", "specimen", "version", "policy"]
        task = dict.fromkeys(fields, "A") | {"active": True, "remaining_steps": 1}
        for key in fields:
            self.assertEqual(check(task, task | {"action": "draft", key: "B"}), "STOP_MISMATCH")
