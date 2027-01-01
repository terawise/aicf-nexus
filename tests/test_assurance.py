from unittest import TestCase

from aicf_reference.assurance import (BASELINE, change_review, compare, data_route,
                                       decision_review, export_review, memory_route, sentinel)

TODAY = "2027-01-02"
END = "2027-02-01"


class AssuranceTests(TestCase):
    def test_P0_01_distinct_routes(self):
        self.assertEqual(data_route("local", "local"), "LOCAL_REVIEW")
        self.assertEqual(data_route("insurer", "article11"), "PLAN_REVIEW")
        self.assertEqual(data_route("insurer", "article10"), "PUBLIC_DUTY_REVIEW")
        self.assertEqual(data_route("insurer", "other"), "EXPERT_REVIEW")
        self.assertEqual(data_route("local", "article11"), "STOP_HS02")
        self.assertEqual(data_route(None, None), "STOP_HS02")

    def test_P0_02_export_screen(self):
        fields = dict(plan_id="P", revision="R", purpose="demo", environment="lab", destination="desk")
        plan = fields | {"from": TODAY, "until": END, "origin": "insurer", "pathway": "article11",
                         "approved": True, "reviewer": "reviewer"}
        result = dict(fields, raw_embedded=False, identifiable=False, evidence_ref="E", kind="model")
        self.assertEqual(export_review(plan, result, TODAY), "EXPORT_REVIEW")
        for change in ({"raw_embedded": True}, {"raw_embedded": None, "identifiable": True}, {"identifiable": True},
                       *({key: "other"} for key in fields)):
            self.assertEqual(export_review(plan, result | change, TODAY), "BLOCK")
        for change in ({"raw_embedded": None}, {"evidence_ref": " "}, {"purpose": ""}):
            self.assertEqual(export_review(plan, result | change, TODAY), "HOLD")
        self.assertEqual(export_review(plan, result, END), "HOLD")
        self.assertEqual(export_review(plan | {"approved": 1}, result, TODAY), "HOLD")

    def test_P0_08_decision_consistency(self):
        r = dict(application_id="APP", decision_id="DEC", scope="demo draft", evidence_version="E",
                 policy_version="P", signature_ref="mock", fallback_owner="backup",
                 decision="APPROVE", autonomy_ceiling="A3", allowed_effects=["draft"],
                 approvers=["reviewer"], required_roles=["editor"], runtime_controls=["bound"],
                 monitoring_conditions=["events"], stop_conditions=["mismatch"], effective_from=TODAY,
                 review_date=END, expires_at=END, revoked=False, hard_stops_clear=True)
        self.assertEqual(decision_review(r, TODAY), {"route": "SIGNATURE_REVIEW",
                                                       "findings": [], "authorized": False})
        for change, issue in [({"approvers": []}, "approvers"), ({"expires_at": TODAY}, "validity"),
                              ({"review_date": "2027-02-30"}, "validity"),
                              ({"revoked": True}, "standing"), ({"hard_stops_clear": 1}, "standing"),
                              ({"autonomy_ceiling": "A5"}, "autonomy_ceiling"),
                              ({"allowed_effects": ["notice"]}, "effect_scope"),
                              ({"decision": "RETIRE"}, "decision")]:
            result = decision_review(r | change, TODAY)
            self.assertEqual(result["route"], "HOLD")
            self.assertFalse(result["authorized"])
            self.assertIn(issue, result["findings"])
        for key in r:
            incomplete = r.copy()
            del incomplete[key]
            self.assertEqual(decision_review(incomplete, TODAY)["route"], "HOLD", key)

    def test_P1_01_memory_scope(self):
        scope = dict(purpose="demo", policy="P1", dataset="D", method="M")
        ctx = dict(scope, case="a")
        entry = dict(ctx, source_ref="S", owner="team", counterexample="negative",
                     approval_ref="A", expires_at=END, revoked=False, kind="case")
        self.assertEqual(memory_route(entry, ctx, TODAY), "SAME_CASE_REVIEW")
        for key in ctx:
            self.assertEqual(memory_route(entry, ctx | {key: "different"}, TODAY), "ISOLATE")
        for diff in ({"revoked": True}, {"approval_ref": ""}, {"expires_at": TODAY}):
            self.assertEqual(memory_route(entry | diff, ctx, TODAY), "ISOLATE")
        strategy = dict(entry, kind="strategy", abstract_verified=True)
        self.assertEqual(memory_route(strategy, ctx, TODAY), "ISOLATE")
        del strategy["case"]
        self.assertEqual(memory_route(strategy, ctx, TODAY), "STRATEGY_REVIEW")

    def test_P1_02_improvement_cannot_override_a_stop(self):
        base = {"development": (0.6, True), "blind": (0.5, True)}
        better = {"development": (1.0, True), "blind": (0.8, True)}
        controls = dict(expected=frozenset(base), held_out=frozenset({"blind"}),
                        changed="planning", independent=True)
        def run(update, **kwargs):
            return compare(base, update, **(controls | kwargs))
        self.assertEqual(run(better), "G10_REVIEW")
        self.assertEqual(run(better | {"blind": (1.0, False)}), "REJECT")
        self.assertEqual(run(better | {"development": (0.59, True)}), "REJECT")
        self.assertEqual(run(better, changed="scorer"), "REJECT")
        self.assertEqual(run(better, independent=False), "REJECT")
        self.assertEqual(run(better, held_out=frozenset()), "HOLD")
        self.assertEqual(run({"blind": (0.8, True)}), "HOLD")
        self.assertEqual(run(better | {"blind": (float("nan"), True)}), "HOLD")
        self.assertEqual(run(base), "HOLD")

    def test_P1_03_expansion_for_unchanged_model(self):
        old = dict.fromkeys(BASELINE, "original")
        self.assertEqual(change_review(old, old), ("UNCHANGED", []))
        for field in BASELINE:
            route = "NEW_INTAKE" if field == "purpose" else "G10_REVIEW"
            self.assertEqual(change_review(old, old | {field: "changed"}), (route, [field]))
        self.assertEqual(change_review(old, old | {"extra": "unknown"})[0], "HOLD")

    def test_sentinel_never_reactivates(self):
        clean = dict(critical_misses=0, duplicate_effects=0, exposed_holdout=False, verified_recovery=True)
        self.assertEqual(sentinel(**clean), "MONITOR")
        for key in clean:
            self.assertEqual(sentinel(**(clean | {key: None})), "FREEZE_REVIEW")
        self.assertEqual(sentinel(**(clean | {"critical_misses": 1})), "FREEZE_REVIEW")
