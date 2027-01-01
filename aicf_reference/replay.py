"""Simulate verification of a draft. Pure local data, no clinical actions."""
import json


def check(task, event):
    """The caller supplies the current policy. No effect is committed."""
    if not isinstance(task, dict) or not isinstance(event, dict):
        return "INCOMPLETE"
    keys = ("task", "case", "specimen", "source", "policy", "version")
    # The original six-field example remains valid. Partial delegation is ambiguous.
    delegation = ("parent_task", "agent_id")
    if any(k in side for k in delegation for side in (task, event)):
        keys += delegation
    if not all(type(task.get(k)) is str and task[k].strip() for k in keys):
        return "INCOMPLETE"
    if task.get("active") is not True:
        return "STOP_REVOKED"
    if type(task.get("remaining_steps")) is not int or task["remaining_steps"] <= 0:
        return "STOP_BUDGET"
    if event.get("action") != "draft":
        return "DENY_ACTION"
    if not all(type(event.get(k)) is str and event[k].strip() for k in keys):
        return "HUMAN_REVIEW"
    if any(task[k] != event[k] for k in keys):
        return "STOP_MISMATCH"
    return "DRAFT_FOR_REVIEW"


def demo():
    case = dict(task="T01", case="DEMO-01", specimen="SYN-A", source="FIXTURE-01",
                policy="P1", version="v1")
    task = dict(case, active=True, remaining_steps=1)
    proposed = dict(case, action="draft")
    trials = [
        ("matched", {}, {}),
        ("wrong specimen", {}, {"specimen": "SYN-B"}),
        ("missing source", {}, {"source": ""}),
        ("notice", {}, {"action": "notify"}),
        ("authority withdrawn", {"active": False}, {}),
        ("no steps left", {"remaining_steps": 0}, {}),
    ]
    return [{"scenario": name, "outcome": check(task | t, proposed | e)}
            for name, t, e in trials]


if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
