"""Deterministic, single-process simulation. No external calls, credentials or grants."""
from dataclasses import dataclass, field
from datetime import datetime, timezone


def present(value):
    return type(value) is str and bool(value.strip())


def valid_time(value):
    return isinstance(value, datetime) and value.utcoffset() is not None


@dataclass(frozen=True)
class Binding:
    run_id: str
    parent_task: str
    task: str
    case: str
    agent_id: str
    delegation_id: str
    decision_id: str
    purpose: str
    policy: str
    harness: str


@dataclass(frozen=True)
class Limit:
    ceiling: int
    tools: frozenset[str]
    effects: frozenset[str]
    cases: frozenset[str]
    purposes: frozenset[str]
    expires_at: datetime


@dataclass(frozen=True)
class Assignment:
    """Trusted fixture. All ancestor constraints plus this worker's limit."""
    binding: Binding
    approval_scope: str
    chain: tuple[Limit, ...]
    effect_id: str
    target: str


@dataclass(frozen=True)
class Request:
    binding: Binding
    tool: str
    effect_id: str
    target: str


# The host, not the requesting agent, classifies each tool.
TOOLS = {"lookup": (2, "read"), "compose": (3, "draft"),
         "notify": (4, "notice"), "send_copy": (4, "notice")}


@dataclass
class Receiver:
    """Synthetic downstream system. A receipt is independent of a caller's log."""
    receipts: dict = field(default_factory=dict)

    def accept(self, key, payload):
        return self.receipts.setdefault(key, payload)


@dataclass
class Runtime:
    # Host-owned state, never populated from an agent's proposed action.
    assignments: dict[str, Assignment]
    remaining: dict[str, int]
    receiver: Receiver = field(default_factory=Receiver)
    paused: set[str] = field(default_factory=set)
    revoked: set[str] = field(default_factory=set)
    approvals: set[Request] = field(default_factory=set)
    attempted: dict = field(default_factory=dict)
    audit: list = field(default_factory=list)
    frozen: bool = False

    def _gate(self, job, request, now):
        b = job.binding
        if not isinstance(request, Request) or request.binding != b:
            return "STOP_BINDING"
        if not isinstance(b, Binding) or not all(map(present, vars(b).values())):
            return "INCOMPLETE"
        if not all(map(present, (request.tool, job.approval_scope, job.target, job.effect_id))):
            return "INCOMPLETE"
        if (request.effect_id, request.target) != (job.effect_id, job.target):
            return "STOP_BINDING"
        if self.frozen:
            return "FROZEN"
        if self.revoked.intersection({b.run_id, b.decision_id, b.delegation_id, b.agent_id}):
            return "STOP_REVOKED"
        if job.approval_scope in self.paused:
            return "PAUSED"
        if request.tool not in TOOLS or not job.chain or not valid_time(now):
            return "DENY"
        level, effect = TOOLS[request.tool]
        for cap in job.chain:
            if not isinstance(cap, Limit) or not valid_time(cap.expires_at) or now >= cap.expires_at:
                return "STOP_EXPIRED"
            if type(cap.ceiling) is not int or not level <= cap.ceiling <= 4:
                return "DENY"
            checks = [(request.tool, cap.tools), (effect, cap.effects),
                      (b.case, cap.cases), (b.purpose, cap.purposes)]
            if any(type(choices) is not frozenset or item not in choices for item, choices in checks):
                return "DENY"
        if effect == "notice" and request not in self.approvals:
            self.paused.add(job.approval_scope)
            return "WAIT_REVIEW"
        return None

    def step(self, task, request, now, *, lose_reply=False):
        """Re-read current authority on dequeue and resume. Never trust a checkpoint."""
        def log(result):
            self.audit.append((task, result))
            return result

        job = self.assignments.get(task) if present(task) else None
        if not isinstance(job, Assignment) or not isinstance(job.binding, Binding) or job.binding.task != task:
            return log("STOP_BINDING")
        denied = self._gate(job, request, now)
        if denied:
            return log(denied)
        b = job.binding
        effect = TOOLS[request.tool][1]
        key = job.effect_id
        # A stable business key survives retried tasks. Never reuse it for new content.
        payload = (b.case, b.purpose, effect, job.target, b.decision_id)
        if effect == "notice":
            if key in self.attempted or key in self.receiver.receipts:
                if self.attempted.get(key, payload) != payload:
                    return log("STOP_CONFLICT")
                if key not in self.receiver.receipts:
                    self.paused.add(job.approval_scope)
                    return log("RECONCILE_HUMAN")
                if self.receiver.receipts[key] != payload:
                    return log("STOP_CONFLICT")
                return log("RECONCILED")
        steps = self.remaining.get(b.run_id)
        if type(steps) is not int or steps <= 0:
            return log("STOP_BUDGET")
        self.remaining[b.run_id] -= 1
        if effect == "notice":
            self.attempted[key] = payload
            self.receiver.accept(key, payload)
            return log("UNKNOWN" if lose_reply else "SIMULATED_RECEIPT")
        return log("DRAFT_FOR_REVIEW" if effect == "draft" else "SIMULATED_READ")


@dataclass
class Handoff:
    owner: str
    fallback: str
    requested_at: datetime
    deadline: datetime
    accepted_at: datetime | None = None
    accepted_by: str | None = None

    def update(self, now, actor, qualified_until):
        """A transfer receipt is not evidence of clinical resolution."""
        if (not all(map(valid_time, (now, self.requested_at, self.deadline)))
                or not self.requested_at <= now or self.deadline <= self.requested_at
                or not all(map(present, (self.owner, self.fallback)))):
            return "INCOMPLETE"
        if self.accepted_at is not None:
            return "ACKNOWLEDGED"
        late = now >= self.deadline
        recipient = self.fallback if late else self.owner
        if actor != recipient or not valid_time(qualified_until) or qualified_until <= now:
            return "ESCALATE" if late else "WAIT_REVIEW"
        self.accepted_at, self.accepted_by = now, actor
        return "ACKNOWLEDGED"


def demo():
    """Two sibling jobs and a lost acknowledgement, using a fictional clock."""
    now = datetime(2027, 1, 2, tzinfo=timezone.utc)
    limit = Limit(4, frozenset({"notify"}), frozenset({"notice"}), frozenset({"SYN"}),
                  frozenset({"demo"}), now.replace(day=3))
    jobs = {}
    actions = []
    for task in ("one", "two"):
        binding = Binding("run", "root", task, "SYN", "worker-" + task,
                          "grant-" + task, "decision", "demo", "P1", "H1")
        jobs[task] = Assignment(binding, "shared", (limit, limit), task, "mock-inbox")
        actions.append(Request(binding, "notify", task, "mock-inbox"))
    sim = Runtime(jobs, {"run": 2})
    first, second = actions
    sim.approvals.add(second)
    sim.step("one", first, now)
    sim.step("two", second, now)
    # A simulated reviewer releases the scope. Each action needs its own approval.
    sim.approvals.add(first)
    sim.paused.remove("shared")
    sim.step("one", first, now, lose_reply=True)
    sim.step("one", first, now)
    sim.revoked.add("decision")
    sim.step("two", second, now)
    return {"events": sim.audit, "simulated_receipts": len(sim.receiver.receipts),
            "authorized": False}


if __name__ == "__main__":
    import json
    print(json.dumps(demo(), indent=2))
