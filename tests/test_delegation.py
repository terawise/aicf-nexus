"""Synthetic assurance tests. No model, network or delays."""
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from unittest import TestCase

from aicf_reference.replay import check
from aicf_reference.runtime import Assignment, Binding, Handoff, Limit, Request, Runtime, demo

NOW = datetime(2027, 1, 2, tzinfo=timezone.utc)
END = NOW + timedelta(hours=1)


class RuntimeTests(TestCase):
    def setUp(self):
        self.host = Runtime({}, {"run": 4})
        self.cap = Limit(4, frozenset({"notify", "send_copy", "lookup", "compose"}),
                         frozenset({"notice", "read", "draft"}), frozenset({"SYN"}),
                         frozenset({"demo"}), END)
        self.a = self.add("A", "group")
        self.b = self.add("B", "group")
        self.c = self.add("C", "other")
        self.host.approvals.update((self.b, self.c))

    def add(self, task, group):
        b = Binding("run", "parent", task, "SYN", "agent-" + task, "grant-" + task,
                    "decision-" + group, "demo", "P1", "H1")
        self.host.assignments[task] = Assignment(b, group, (self.cap, self.cap), task, "sim")
        return Request(b, "notify", task, "sim")

    def run_action(self, req, **kwargs):
        return self.host.step(req.binding.task, req, NOW, **kwargs)

    def test_P0_03_delegation_binding(self):
        good = replace(self.a, tool="compose")
        for field in vars(good.binding):
            bad = replace(good, binding=replace(good.binding, **{field: "foreign"}))
            self.assertEqual(self.host.step("A", bad, NOW), "STOP_BINDING", field)
        self.assertEqual(self.run_action(good), "DRAFT_FOR_REVIEW")

    def test_legacy_replay_rejects_partial_delegation(self):
        base = dict.fromkeys(("task", "case", "specimen", "source", "policy", "version"), "X")
        t = dict(base, active=True, remaining_steps=1)
        e = dict(base, action="draft")
        pair = dict(parent_task="root", agent_id="agent")
        self.assertEqual(check(t, e | pair), "INCOMPLETE")
        self.assertEqual(check(t | pair, e), "HUMAN_REVIEW")
        self.assertEqual(check(t | pair, e | pair), "DRAFT_FOR_REVIEW")
        for key in pair:
            self.assertEqual(check(t | pair, e | pair | {key: "other"}), "STOP_MISMATCH")

    def test_P0_04_parent_restrictions_and_aliases(self):
        for field, value in (("ceiling", 2), ("ceiling", True), ("tools", frozenset()),
                             ("effects", frozenset({"read"})), ("cases", frozenset({"OTHER"})),
                             ("purposes", frozenset({"OTHER"}))):
            for tool in ("notify", "send_copy", "unknown"):
                cap = replace(self.cap, **{field: value})
                job = self.host.assignments["B"]
                self.host.assignments["B"] = replace(job, chain=(cap, self.cap))
                self.assertEqual(self.run_action(replace(self.b, tool=tool)), "DENY")
        self.assertFalse(self.host.receiver.receipts)

    def test_P0_05_sibling_pause_is_scoped(self):
        self.assertEqual(self.run_action(self.a), "WAIT_REVIEW")
        self.assertEqual(self.run_action(self.b), "PAUSED")
        self.assertEqual(self.run_action(self.c), "SIMULATED_RECEIPT")
        self.assertEqual(set(self.host.receiver.receipts), {"C"})
        self.host.paused.clear()
        self.assertEqual(self.run_action(self.a), "WAIT_REVIEW")

    def test_P0_06_checkpoint_has_no_authority(self):
        queued = self.b
        for field in ("run_id", "agent_id", "decision_id", "delegation_id"):
            self.host.revoked = {getattr(queued.binding, field)}
            self.assertEqual(self.run_action(queued), "STOP_REVOKED")
        self.host.revoked.clear()
        self.assertEqual(self.host.step("B", queued, END), "STOP_EXPIRED")
        self.assertFalse(self.host.receiver.receipts)

    def test_P0_07_lost_receipt_reconciles(self):
        self.host.remaining["run"] = 1
        self.assertEqual(self.run_action(self.b, lose_reply=True), "UNKNOWN")
        self.assertEqual(self.run_action(self.b), "RECONCILED")
        self.assertEqual(self.run_action(self.c), "STOP_BUDGET")
        self.assertEqual(len(self.host.receiver.receipts), 1)
        self.host.receiver.receipts.clear()
        self.assertEqual(self.run_action(self.b), "RECONCILE_HUMAN")
        self.assertEqual(self.run_action(self.a), "PAUSED")
        self.assertFalse(self.host.receiver.receipts)

    def test_retry_key_cannot_change_target(self):
        self.run_action(self.b)
        other = replace(self.b, target="other")
        self.assertEqual(self.run_action(other), "STOP_BINDING")
        self.host.approvals.add(other)
        self.host.assignments["B"] = replace(self.host.assignments["B"], target="other")
        self.assertEqual(self.run_action(other), "STOP_CONFLICT")
        self.assertEqual(len(self.host.receiver.receipts), 1)

    def test_reconcile_from_receiver_after_restart(self):
        self.run_action(self.c, lose_reply=True)
        fresh = Runtime(self.host.assignments, {"run": 3}, receiver=self.host.receiver)
        fresh.approvals.add(self.c)
        self.assertEqual(fresh.step("C", self.c, NOW), "RECONCILED")
        self.assertEqual(len(fresh.receiver.receipts), 1)

    def test_P0_09_acknowledgment_is_required(self):
        h = Handoff("primary", "backup", NOW, END)
        self.assertEqual(h.update(NOW, None, None), "WAIT_REVIEW")
        self.assertEqual(h.update(NOW, "primary", NOW), "WAIT_REVIEW")
        self.assertEqual(h.update(END, "primary", END + timedelta(days=1)), "ESCALATE")
        self.assertIsNone(h.accepted_at)
        self.assertEqual(h.update(END, "backup", END + timedelta(days=1)), "ACKNOWLEDGED")
        self.assertEqual((h.accepted_by, h.accepted_at), ("backup", END))

    def test_frozen_and_untrusted_inputs(self):
        self.host.frozen = True
        self.assertEqual(self.run_action(self.b), "FROZEN")
        self.host.frozen = False
        self.assertEqual(self.host.step("B", self.b, END.replace(tzinfo=None)), "DENY")
        self.assertEqual(self.host.step("A", None, NOW), "STOP_BINDING")
        self.assertEqual(self.run_action(replace(self.b, tool=[])), "INCOMPLETE")
        self.assertEqual(self.host.remaining["run"], 4)

    def test_demo_has_no_authority(self):
        result = demo()
        self.assertEqual([v for _, v in result["events"]],
                         ["WAIT_REVIEW", "PAUSED", "UNKNOWN", "RECONCILED", "STOP_REVOKED"])
        self.assertEqual(result["simulated_receipts"], 1)
        self.assertFalse(result["authorized"])
