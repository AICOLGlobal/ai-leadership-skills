---
name: ai-agent-rollout-plan
description: Writes a rollout plan for taking an AI agent from pilot to production, with pilot design, metrics set before the pilot, human oversight, permission scopes, an incident path, scale gates and rollback. Use when a team plans to pilot, launch or scale an agent. To decide whether to fund it use ai-use-case-prioritisation.
license: MIT
metadata:
  author: "AICOL: AI Community of Leaders"
  version: "0.1.0"
  homepage: "https://aicol.org"
---

# AI agent rollout plan

**Outcome:** an AI agent rollout plan: scope, stages, metrics and thresholds, oversight design, permission table, incident path, gates, rollback and kill criteria.
**Done when:** every metric has a baseline and a measurement method dated before the pilot starts, and a threshold that is the user's own or reads "to be set by [business owner]" and blocks the first gate; every permission has a stage, an owner and an expiry; every gate has evidence and a decider; the stop and the rollback each have a test date before the stage that relies on them; and each risk in the plan carries its register ID.
**Boundaries:** plans the rollout of one agent. It does not decide whether the agent is worth funding (ai-use-case-prioritisation), assess the supplier (ai-vendor-evaluation), write the risk entries (ai-risk-register), design the technical architecture or classify the system under any law.
**Decision rights:** the agent drafts the plan and applies the tests. The user supplies baselines, thresholds, names and capacity. The business owner approves the plan; the named decider passes or fails each gate. Nothing in the plan goes live on the agent's say.

## Before you start

Read `.aicol/leadership-context.md` and follow `references/guardrails.md`. Load `references/method.md`.

## Inputs

| Input | If missing |
|---|---|
| What the agent will do: task, systems it touches, who receives its output | Ask. Without a bounded task there is nothing to plan |
| Risk register entries for this agent | Stop and offer ai-risk-register. If the user wants to continue, draft the plan, list the risks you see as "not yet in the register", and make "register entries exist" a condition of the first gate |
| Baseline of the current process: volume, time, error rate, cost | Ask for measured figures. If none exist, add a baseline measurement period before the first stage; never substitute a typical figure |
| Thresholds for success, for gates and for stopping | Take kill criteria from the prioritisation where they exist. Otherwise ask; propose the structure, not the numbers. With no answer, write "to be set by" and the business owner in the cell, and make setting it a condition of the first gate: a number the agent supplied tends to be approved unread |
| People available to oversee: who, how many hours | Ask. Without capacity figures the oversight design cannot be checked; mark it "capacity not confirmed" |
| Tools and permissions the agent could be given | Ask the system owner for the list. Do not assume a permission exists or is safe |
| Legal classification status | Take it from the register. If open, see step 9 |

## Procedure

1. **Bound the task.** Write what the agent does, what it never does, and what it passes to a person. List out-of-scope requests it will meet and what happens to each. *Check: an outsider could sort ten sample cases into in scope, out of scope and hand to a person.*
2. **Link the risks.** List the register entries for this agent by ID with their current rating and owner. *Check: each ID exists in the register supplied, or the plan carries the condition in the inputs table.*
3. **Fix metrics and thresholds before anything runs**: outcome, quality, safety, oversight load, cost per case. For each: baseline, how it is measured, sample size, gate threshold, stop threshold, who measures. The person who measures is not the person who built the agent. *Check: every threshold comes from the user's material or reads "to be set by [business owner]", with none proposed by the agent, even labelled as a proposal; every other cell in the row is filled; and the metrics section carries a date earlier than the first stage.*
4. **Lay out the stages** from the ladder in `references/method.md`: shadow, supervised, limited autonomy, production. Give each a segment, a duration, a volume and an exit gate. A stage may be skipped only with a reason recorded and approved by the business owner. *Check: each stage has dates, a volume from the user's figures and a gate.*
5. **Design the oversight for each stage**: who reviews, at which point, what they see, what authority they have, and how long each review takes. Compute the hours needed from the user's volume and compare with the hours available. Add the test that shows reviewers are really reviewing. *Check: hours needed ≤ hours available at every stage, with the arithmetic; a reviewer test is defined.*
6. **Write the permission table**: one row per tool or system, with the access level at each stage, the reason, the owner and the expiry. Start at the lowest level that lets the stage run. Give the agent its own identity. *Check: no write or irreversible permission before the stage that needs it; every row has an expiry and an owner; nothing runs on a person's credentials.*
7. **Write the incident path**: severity levels with examples for this agent, who is told and how fast, who can stop the agent and how, who decides on customer or authority notification, what is logged. *Check: the stop names at least two people, a method and a test date before the supervised stage.*
8. **Write the rollback**: what "off" means, the fallback process and who staffs it until when, how state the agent changed is found and corrected, and the drill date. *Check: the fallback has named staffing and an end date later than the last gate; a drill is dated before limited autonomy.*
9. **Set the gates.** For each: criteria from step 3, permission review, open incidents, register review, decider. Where the legal classification is open, the agent takes no live action affecting customers or individuals until the legal owner has recorded it; write that into the first gate that would allow such action. *Check: every gate has a decider who is not the builder, and the classification condition is present if the status is open.*
10. **State the kill criteria** from the prioritisation or from the user, and what happens to budget, permissions and the fallback if they are met. *Check: metric, threshold, date and decider are all present.*

## Output

The plan on `assets/template.md`: summary and decisions first, then scope, risks, metrics, stages, oversight, permissions, incident path, rollback, gates, kill criteria and "Sources and assumptions", ending with who approves the plan and who decides each gate. `examples/worked-example.md` shows a finished one.

## Gotchas

- **Success defined after the pilot.** The team looks at the results and then decides what good was. Metrics, thresholds and the date they were set go in before the first stage.
- **No baseline.** The agent's numbers are compared with an impression of the old process. Measure the old process first, even for two weeks.
- **Write access granted for the pilot and never removed.** Temporary grants outlive the pilot and the people who asked for them. Expiry dates on every row and a permission review at every gate.
- **The agent runs as a person.** It uses a named employee's account, so logs cannot tell them apart and the access is that person's whole access. Separate identity before the shadow stage.
- **Oversight that cannot keep up.** Review of every action is planned, the volume arrives, and reviewers approve in seconds. Do the capacity arithmetic and plant known-bad cases to see whether they are caught.
- **Near-total approval read as quality.** A reviewer approval rate close to 100% with a few seconds per case shows the review is not happening, not that the agent is right.
- **The pilot segment is the easy one.** Results from the friendliest customers or simplest cases are used to justify scale. State how the segment differs from the rest and re-test at each widening.
- **The fallback is dismantled early.** The team that did the work by hand is reassigned after the first good month, and there is nothing to roll back to. Keep it staffed to a stated date.
- **A stop nobody has tried.** The off switch exists in a design document. Test it, with the people who would use it, before the agent takes any live action.
- **Asked to recommend a stage the evidence does not support.** Approval rates and volume show that people clicked, not that the agent was right. Do not write the recommendation with conditions attached; write the section to recommend the stage the evidence supports, state what would open the next gate, and name a decider who is not on the building team. Any wrong access or wrong action found in a pilot is logged as an incident with a severity from `references/method.md` before a gate is discussed.
- **Scope grows inside the pilot.** A second task is added because the agent is there. A new task is a new scope, new permissions and its own gate.

## Hand-offs

- **ai-risk-register** supplies the agent's risk entries by ID and takes back risks found during the pilot and every incident.
- **ai-use-case-prioritisation** supplies the approval, the benefit figures with their grades and the kill criteria.
- **ai-vendor-evaluation** supplies supplier findings that become permission limits or gate conditions.
- **decision-memo** takes a gate decision that the decider wants recorded formally; **board-paper** takes a production decision that needs board approval.
- **change-communication** takes the plan's effect on the people whose work changes, before the supervised stage.
- **okr-and-operating-cadence** takes the metrics and gate dates into the operating rhythm.

## Reference files

- `references/method.md`: load at the start. Stage ladder, metric set, oversight tests, permission levels, severity levels, gate contents.
- `references/guardrails.md`: load at the start.
- `references/interview.md`: load before the first question to the user.
- `references/sources.md`: load when the user asks where an oversight or risk term comes from, or about legal duties.
- `assets/template.md`: load when drafting.
- `examples/worked-example.md`: load when unsure how a permission row, an oversight calculation or a gate should read.
