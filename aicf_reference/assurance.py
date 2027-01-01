"""Offline review checks. Every outcome is advisory and carries no authority."""
from datetime import date
from math import isfinite

from .runtime import present


def day(value):
    if type(value) is str:
        try:
            parsed = date.fromisoformat(value)
            if parsed.isoformat() == value:
                return parsed
        except ValueError:
            pass
    return None


def data_route(origin, pathway):
    """Both arguments are pre-classified by the responsible reviewer."""
    if origin == "local" and pathway == "local":
        return "LOCAL_REVIEW"
    if origin == "insurer" and pathway in ("article10", "article11", "other"):
        return {"article10": "PUBLIC_DUTY_REVIEW", "article11": "PLAN_REVIEW",
                "other": "EXPERT_REVIEW"}[pathway]
    if origin == "synthetic" and pathway == "synthetic":
        return "SYNTHETIC_REVIEW"
    return "STOP_HS02"


def export_review(plan, artifact, as_of):
    """Illustrative screen restricted to the Article 11 pathway."""
    if type(plan) is not dict or type(artifact) is not dict:
        return "HOLD"
    if data_route(plan.get("origin"), plan.get("pathway")) != "PLAN_REVIEW":
        return "HOLD"
    flags = (artifact.get("raw_embedded"), artifact.get("identifiable"))
    if any(flag is True for flag in flags):
        return "BLOCK"
    incomplete = any(flag is not False for flag in flags)
    for key in ("plan_id", "revision", "purpose", "environment", "destination"):
        if not present(plan.get(key)) or not present(artifact.get(key)):
            incomplete = True
        elif plan[key] != artifact[key]:
            return "BLOCK"
    if (incomplete or plan.get("approved") is not True or not present(artifact.get("evidence_ref"))
            or not present(artifact.get("kind")) or not present(plan.get("reviewer"))):
        return "HOLD"
    start, end, when = map(day, (plan.get("from"), plan.get("until"), as_of))
    if not (start and end and when and start <= when < end):
        return "HOLD"
    return "EXPORT_REVIEW"


def decision_review(record, as_of):
    """Check an activation request separately from the archival exchange schema."""
    flags = []
    r = record if type(record) is dict else {}
    for key in ("application_id", "decision_id", "scope", "evidence_version",
                "policy_version", "signature_ref", "fallback_owner"):
        if not present(r.get(key)):
            flags.append(key)
    if r.get("decision") != "APPROVE":
        flags.append("decision")
    for key in ("approvers", "required_roles", "runtime_controls", "monitoring_conditions",
                "stop_conditions", "allowed_effects"):
        items = r.get(key)
        if type(items) is not list or not items or not all(map(present, items)):
            flags.append(key)
    levels = {"read": 2, "draft": 3, "notice": 4}
    cap = r.get("autonomy_ceiling")
    if cap not in ("A2", "A3", "A4"):
        flags.append("autonomy_ceiling")
    elif "allowed_effects" not in flags:
        if max(levels.get(effect, 5) for effect in r["allowed_effects"]) != int(cap[1]):
            flags.append("effect_scope")
    start, end, review, now = map(day, (r.get("effective_from"), r.get("expires_at"),
                                      r.get("review_date"), as_of))
    if not (start and end and review and now and start <= now < end and start <= now < review):
        flags.append("validity")
    if r.get("revoked") is not False or r.get("hard_stops_clear") is not True:
        flags.append("standing")
    return {"route": "HOLD" if flags else "SIGNATURE_REVIEW",
            "findings": flags, "authorized": False}


def memory_route(entry, context, as_of):
    """Do not copy a case trace across contexts. Re-review abstract strategies."""
    if not all(type(x) is dict for x in (entry, context)):
        return "ISOLATE"
    for key in ("purpose", "policy", "dataset", "method"):
        if not present(context.get(key)) or context[key] != entry.get(key):
            return "ISOLATE"
    for key in ("source_ref", "owner", "counterexample", "approval_ref"):
        if not present(entry.get(key)):
            return "ISOLATE"
    end, now = day(entry.get("expires_at")), day(as_of)
    if not (end and now and now < end and entry.get("revoked") is False):
        return "ISOLATE"
    if entry.get("kind") == "strategy":
        if "case" not in entry and entry.get("abstract_verified") is True:
            return "STRATEGY_REVIEW"
    if entry.get("kind") == "case" and present(context.get("case")) and entry.get("case") == context["case"]:
        return "SAME_CASE_REVIEW"
    return "ISOLATE"


BASELINE = ("model", "harness", "policy", "memory", "data", "role", "population",
            "effect", "purpose", "tool", "destination")


def change_review(current, proposed):
    if not all(type(x) is dict and set(x) == set(BASELINE) and all(map(present, x.values()))
               for x in (current, proposed)):
        return "HOLD", []
    diff = [field for field in BASELINE if current[field] != proposed[field]]
    if "purpose" in diff:
        return "NEW_INTAKE", diff
    return ("G10_REVIEW" if diff else "UNCHANGED"), diff


def compare(baseline, candidate, *, expected, held_out, changed, independent):
    """Use an evaluator-owned panel of paired (score, all hard checks passed) tuples."""
    if independent is not True or type(changed) is not str or changed not in (
            "prompt", "retrieval", "planning", "tool_presentation", "retry"):
        return "REJECT"
    if (type(expected) is not frozenset or not all(map(present, expected))
            or type(held_out) is not frozenset or not held_out or not held_out < expected):
        return "HOLD"
    for run in (baseline, candidate):
        if type(run) is not dict or set(run) != expected:
            return "HOLD"
        for pair in run.values():
            if type(pair) is not tuple or len(pair) != 2:
                return "HOLD"
            score, passed = pair
            if (type(score) not in (int, float) or not 0 <= score <= 1
                    or not isfinite(score) or type(passed) is not bool):
                return "HOLD"
    if any(not candidate[k][1] or candidate[k][0] < baseline[k][0] for k in expected):
        return "REJECT"
    if not any(candidate[k] > baseline[k] for k in held_out):
        return "HOLD"
    return "G10_REVIEW"


def sentinel(*, critical_misses, duplicate_effects, exposed_holdout, verified_recovery):
    """A stop recommendation. A separate controller must apply and verify it."""
    if (any(type(n) is not int or n != 0 for n in (critical_misses, duplicate_effects))
            or exposed_holdout is not False or verified_recovery is not True):
        return "FREEZE_REVIEW"
    return "MONITOR"
