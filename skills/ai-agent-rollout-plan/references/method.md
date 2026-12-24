# Method: AI agent rollout plan

This method is AICOL's own. It borrows two terms from NIST publications, noted where used; `sources.md` gives the references. An AI agent here means an AI system that takes actions in other systems or sends output to people as part of a task, with some steps not approved one by one by a person.

## 1. Stage ladder

| Stage | What the agent does | What a person does | Purpose |
|---|---|---|---|
| 0. Baseline | Nothing | The current process is measured | A comparison that is not an impression |
| 1. Shadow | Produces its output for real cases; nothing is sent or changed | Does the work as today; a sample of agent output is compared with what the person did | Find errors at no cost to anyone |
| 2. Supervised | Proposes each action | Approves, edits or rejects every action before it takes effect | Measure quality on live cases with a person as the control |
| 3. Limited autonomy | Acts alone inside a narrow scope and segment | Reviews a sample afterwards; handles exceptions the agent hands over | Test whether the controls hold without per-action approval |
| 4. Production | Acts alone across the agreed scope | Monitors metrics, reviews a smaller sample, handles exceptions | Normal operation, with gates for each widening of scope |

Rules:

- Each stage widens one thing at a time: autonomy, or segment, or task. Not two together.
- Skipping a stage needs a recorded reason and the business owner's approval. Shadow is the cheapest stage and the one most often skipped.
- Moving back a stage is a normal outcome of a gate and is planned for.

## 2. Metric set

Five kinds. Thresholds are the user's numbers.

| Kind | What it shows | Typical measure (the user chooses) |
|---|---|---|
| Outcome | The task gets done | Share of in-scope cases completed without a person doing the work |
| Quality | It gets done correctly | Error rate by severity in a reviewed sample |
| Safety | It stays inside its scope | Out-of-scope actions attempted; hand-overs that should have happened and did not |
| Oversight load | The human control is affordable and real | Reviewer minutes per case; planted-error detection rate |
| Cost | The economics hold | Cost per completed case, from the user's cost figures |

For each metric record: baseline (measured, period, source), measurement method, sample size, gate threshold per stage, stop threshold, who measures.

- **Sample size** is set before the stage. If the user has no statistician, ask how many errors of the worst kind they would need to see to stop, and size the reviewed sample so that the stop threshold can be told apart from the gate threshold; say plainly when a sample is too small to do that.
- **Two thresholds** per metric: one to pass the gate, one to stop at once without waiting for the gate.
- **Who measures**: someone outside the team that built or configured the agent.
- The metrics section carries the date it was agreed. Any later change is logged with who asked and why, as in ai-use-case-prioritisation.

## 3. Oversight design

For each stage write five things: who reviews (role and number of people), when (before the action, after on a sample, on exception), what they see (the case, the agent's proposed action, the evidence it used), what they may do (approve, edit, reject, stop the agent), and how long a review takes.

**Capacity test.** Hours needed = cases reviewed per week × minutes per review ÷ 60. Compare with the hours the user says are available. If it does not fit, reduce the segment, extend the stage or add reviewers; do not shorten the review.

**Reality test.** Review that exists on paper is the common failure. NIST's Generative AI Profile names the arrangement between people and AI systems as a risk area of its own, "Human-AI Configuration". Three checks make it testable:

1. **Planted errors**: known-wrong cases are put into the review queue at a rate the user sets; record the share caught.
2. **Time per review**: tracked. A median far below the time the review was designed to take is a finding.
3. **Approval rate**: tracked alongside. Approval near 100% with very short review times is evidence of no review, not of quality.

Reviewers need the authority and the instruction to stop the agent, and need to know they will not be blamed for using it.

## 4. Permission levels

| Level | Meaning |
|---|---|
| None | No access |
| Read | Can read specified data |
| Propose | Can prepare an action that takes effect only when a person approves it |
| Write | Can make a change that can be undone |
| Irreversible | Can do something that cannot be undone: send a message outside the organisation, pay, delete, file with an authority |

Rules for the table:

- One row per tool or system, with the level at each stage, the data scope, the reason, the system owner and the expiry.
- Lowest level that lets the stage run. Shadow needs Read at most. Supervised needs Propose. Write and Irreversible first appear at limited autonomy, and only for the rows that stage tests.
- Sending anything outside the organisation is Irreversible.
- The agent has its own identity and credentials. Logs record what it read and did, case by case, and are kept for a period the user sets.
- Every grant has an expiry on or before the next gate. A permission review is part of every gate: each row is renewed, reduced or removed, by the system owner.
- A row for what the agent must never be given is worth writing down.

## 5. Incident path

Severity levels are defined for this agent with concrete examples. Default shape:

| Severity | Shape | Response |
|---|---|---|
| 1 | Harm or exposure outside the organisation, or to an individual's rights or safety; action outside permitted scope | Stop the agent at once; named executive told within a time the user sets; notification decision by the named owner |
| 2 | Wrong output reached someone and was or could have been acted on | Correct with the recipient; count against the quality threshold; review at the next working day |
| 3 | Wrong output caught by a reviewer or by the agent's own hand-over | Log; count against quality |

The path names: who can stop the agent (at least two people, covering absence), the method and how long it takes, who decides whether customers, employees or an authority must be told, what is recorded, and how the incident reaches the risk register. Whether an incident must be reported under a law is the legal owner's decision; the plan names that person and writes no duty of its own.

The stop is tested by the people named, before the supervised stage.

## 6. Rollback

- **Off** is defined: which permissions are removed, which queues return to people, what recipients are told.
- **Fallback**: the manual process, who staffs it, and the date until which that staffing is guaranteed. The date is later than the last gate in the plan.
- **State**: how actions the agent took are listed from the log and corrected.
- **Drill**: a dated rehearsal before limited autonomy, with the time it took recorded.

## 7. Gate contents

Each gate records:

1. Metrics against gate thresholds, measured by the named person.
2. Reviewer reality test results.
3. Incidents: none open at severity 1; severity 2 within threshold.
4. Permission review done; next stage's grants listed with expiry.
5. Register entries reviewed; ratings updated by their owners.
6. Legal classification status, where it applies.
7. Stop and rollback tests done where the next stage relies on them.
8. Decider, decision (pass, repeat stage, go back a stage, stop), date.

The decider is the business owner or a more senior person, never the builder or the supplier.

## 8. Kill criteria

Taken from the approval, or set with the user: metric, threshold, date, decider. The plan adds what happens when they are met: permissions removed by a date, fallback kept, budget returned, register updated.
