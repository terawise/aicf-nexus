"""Route a synthetic dossier for review. No route is an admission or a grant."""
from __future__ import annotations

import json
from importlib.resources import files

CATALOG = json.loads(files(__package__).joinpath("catalog.json").read_text(encoding="utf-8"))
QUESTIONS = CATALOG["screen"]
STOPS = CATALOG["hard_stops"]
CONTROLS = CATALOG["controls"]
DOMAINS = ("AL", "GR", "CA", "FO", "PR", "VI")
CEILINGS = ("legal", "governance", "care", "forge", "prism", "clinical",
            "continuity", "vital", "corrigibility", "risk")
REQUIRED = {"application_id", "intended_use", "version", "risk", "requested_autonomy",
            "ceilings", "screen", "hard_stops", "controls", "evidence", "evidence_level",
            "real_workflow"}


def _level(value, prefix):
    if type(value) is str and value in {f"{prefix}{n}" for n in range(6)}:
        return int(value[1])
    return None


def _nonempty(value):
    return type(value) is str and bool(value.strip())


def _section(data, field):
    part = data.get(field)
    return part if type(part) is dict else {}


def _check_keys(data, expected, label, missing):
    expected = set(expected)
    missing.extend(f"{label}.{k}" for k in sorted(expected - set(data)))
    if set(data) - expected:
        missing.append(f"{label}.unexpected_field")


def _screen(answers):
    stop, missing, expert = [], [], []
    _check_keys(answers, QUESTIONS, "screen", missing)
    for key, rule in QUESTIONS.items():
        if key not in answers:
            continue
        value = answers[key]
        if value is None:
            expert.append(key)
        elif type(value) is not bool:
            missing.append(f"screen.{key}")
        elif value != rule["expected"]:
            (stop if rule["mismatch"] == "STOP" else expert).append(key)
    return stop, missing, expert


def rapid_screen(answers):
    """Unknown answers need expert review. An absent answer is incomplete."""
    stop, missing, expert = _screen(answers if type(answers) is dict else {})
    route = ("STOP" if stop else "INCOMPLETE" if missing else
             "EXPERT_REVIEW" if expert else "STANDARD_PROFILE")
    return {"route": route, "stop": stop, "missing": missing, "expert": expert}


def decide(data):
    """Evaluate completeness and published routing rules, never approve deployment."""
    if type(data) is not dict:
        data = {}
    stop, missing, expert = _screen(_section(data, "screen"))
    _check_keys(data, REQUIRED, "case", missing)
    for field in ("application_id", "version", "intended_use"):
        if not _nonempty(data.get(field)):
            missing.append(field)

    stops = _section(data, "hard_stops")
    _check_keys(stops, STOPS, "hard_stops", missing)
    for name in STOPS:
        if stops.get(name) == "STOP":
            stop.append(name)
        elif stops.get(name) != "CLEAR":
            missing.append(f"hard_stops.{name}")

    risk = _level(data.get("risk"), "R")
    requested = _level(data.get("requested_autonomy"), "A")
    level = _level(data.get("evidence_level"), "E")
    for field, value in (("risk", risk), ("requested_autonomy", requested),
                         ("evidence_level", level)):
        if value is None:
            missing.append(field)
    if risk == 5:
        stop.append("R5")
    if requested == 5:
        stop.append("A5")
    if type(data.get("real_workflow")) is not bool:
        missing.append("real_workflow")
    # Either declaration can establish contact with real people/data or a real workflow.
    real = data.get("real_workflow") is True or _section(data, "screen").get("Q4") is True
    if real:
        expert.append("real_workflow")
        if level is not None and level < 2:
            stop.append("HS-08")
    if risk in (3, 4) or requested in (3, 4):
        expert.append("elevated_scope")

    bounds = _section(data, "ceilings")
    _check_keys(bounds, CEILINGS, "ceilings", missing)
    valid = []
    for field in CEILINGS:
        cap = _level(bounds.get(field), "A")
        if cap is None or cap > 4:
            missing.append(f"ceilings.{field}")
        else:
            valid.append(cap)
    if requested is not None and any(requested > cap for cap in valid):
        stop.append("HS-10")
    ceiling = f"A{min(valid)}" if len(valid) == len(CEILINGS) else None

    evidence = _section(data, "evidence")
    _check_keys(evidence, DOMAINS, "evidence", missing)
    for domain in DOMAINS:
        if not _nonempty(evidence.get(domain)):
            missing.append(f"evidence.{domain}")
    scores = _section(data, "controls")
    _check_keys(scores, CONTROLS, "controls", missing)
    means = {}
    for domain in DOMAINS:
        series = []
        for i in range(1, 5):
            key = f"{domain}-{i:02d}"
            value = scores.get(key)
            if type(value) is int and 0 <= value <= 4:
                series.append(value)
            else:
                missing.append(f"controls.{key}")
        if len(series) == 4:
            means[domain] = sum(series) / 4
    floor = min(means.values()) if len(means) == len(DOMAINS) else None
    if stop:
        route = "STOP"
    elif missing:
        route = "INCOMPLETE"
    elif floor < 2:
        route = "REMEDIATE"
    elif expert:
        route = "EXPERT_REVIEW"
    elif floor < 3 or level < 2:
        route = "SANDBOX_REVIEW"
    else:
        route = "COMMITTEE_REVIEW"
    return {"route": route, "authorized": False, "stop": sorted(set(stop)),
            "missing": sorted(set(missing)), "expert": sorted(set(expert)),
            "declared_ceiling": ceiling, "lowest_domain_mean": floor}


def parse_case(text):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate JSON key")
            result[key] = value
        return result

    def invalid(_):
        raise ValueError("Non-finite number")

    return json.loads(text, object_pairs_hook=unique, parse_constant=invalid)
