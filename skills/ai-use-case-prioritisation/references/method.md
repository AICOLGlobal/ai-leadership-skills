# Method: AI use case prioritisation

This method is AICOL's own. It relies on no external scoring framework. The only outside references are for the risk tier, and they are listed in `sources.md`.

## 1. The scale lock

The scale lock is a short record made before scoring: dimensions, weights, anchors, money bands, the date, and who set them. It should be set by the person who owns the portfolio and the person who owns the money, not by any use case sponsor.

### Default structure

Offer this structure. The user may change dimensions and weights before the lock; the money bands are always the user's.

**Value (weights sum to 100%)**

| Dimension | Default weight | What 1 means | What 3 means | What 5 means |
|---|---|---|---|---|
| Net yearly benefit at steady state, after run cost | 50% | Lowest band set by the user | Middle band | Highest band |
| Strategic fit | 30% | Serves no stated objective | Supports one stated objective indirectly | Moves the measure of a stated objective directly |
| Time to first measured value | 20% | Longest band set by the user | Middle band | Shortest band |

**Feasibility (equal weights by default)**

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Data readiness | Data does not exist or cannot lawfully be used | Exists, known gaps, a fix is planned and owned | In use today for a similar purpose, quality measured |
| Process and integration readiness | Process undocumented; target systems have no interface | Process documented; interface exists but is untested for this use | Stable process; interface in use |
| People and capacity | No one available with the skill | Skill exists, capacity is contested | Named people with time allocated |
| Adoption | No business owner; users not consulted | Owner named; users consulted, concerns open | Owner accountable for the benefit; users asked for it |

Scores 2 and 4 fall between the anchors. Money bands and time bands are five ranges in the organisation's currency and in months, written into the lock. Do not propose band values; ask for the smallest benefit the organisation would bother to track and the size at which the executive team would notice, and let the user set the five ranges between them.

### Score arithmetic

Value score = sum of (dimension score × weight). Feasibility score likewise. Show one decimal. Treat scores within 0.3 of each other as tied.

## 2. The intake form

One per use case. The fields are in `assets/template.md`. Three rules carry most of the weight.

**Evidence grade on every figure**

| Grade | Meaning |
|---|---|
| M | Measured: taken from a system or a time study, with the period stated |
| E | Estimate by the business owner, with the basis written down |
| A | Assumption: no measurement and no stated basis, or a supplier's claim |

**Counted and not counted.** A benefit is counted only when a named budget owner agrees how it will show up: a lower budget line, a hire not made, people redeployed to named work, cash recovered. Everything else is recorded under "claimed, not counted" so the sponsor sees it was heard.

**Net benefit.** Net yearly benefit = counted yearly benefit − yearly run cost. Run cost includes licences or usage, monitoring, support, and the time of people who review output, all from the user's figures. Show the arithmetic in the form.

## 3. Risk tier

The tier decides the approval route and the conditions attached to a decision. It is not a score and does not enter the ranking.

| Tier | Trigger (any one) | Consequence |
|---|---|---|
| 1 | Output is used in decisions or recommendations about individuals (for example hiring, performance, pay, credit, access to a service); safety of people depends on it; it uses special categories of personal data; or anyone involved thinks it may be regulated as high-risk or prohibited | No build or purchase until the legal owner has recorded a classification. Record "legal classification needed", the owner and a due date. Enters the risk register |
| 2 | Output reaches customers or the public without a person approving each item; the system acts in other systems; it processes personal data at scale; or it sits inside a regulated process | Enters the risk register before approval. An agent needs a rollout plan before any live action |
| 3 | Internal use; a person uses the output as a draft or a list to check; no personal data beyond business contact details | Standard approval |

The tier 1 triggers are a management screen, written to be broad. They are not the legal test. Whether a system is prohibited or high-risk under Regulation (EU) 2024/1689 is decided by the organisation's legal owner against the current text (see `sources.md`). This skill records that the question is open and who owns it; it never answers it.

When in doubt between two tiers, take the higher one and say why.

## 4. Decision rules

| Decision | Rule |
|---|---|
| **Fund** | Value ≥ the user's funding threshold, feasibility ≥ the user's feasibility threshold, net benefit graded M or E, tier conditions met |
| **Pilot** | Value above threshold but the main benefit figure is graded A, or one feasibility dimension is unproven. Approved for a fixed period and budget with kill criteria |
| **Prepare** | Value above threshold, feasibility blocked by something fixable (usually data). Fund only the fix; name the re-score date |
| **Refer** | Tier 1 with value above threshold: nothing proceeds until the legal classification is recorded |
| **Stop** | Value below threshold, or net benefit not provided after being asked for, or tier 1 with low value |

Ask the user for the two thresholds before scoring, and take them from the context file if it records them. If the organisation has none, do not supply one: show where each proposal falls on the two scales, ask the decision owner to set both thresholds before seeing the ranked list, and record who set them and when.

Rank by value score, then feasibility. Dependencies override rank: a use case that needs another's data or platform work cannot start first.

## 5. Sensitivity test

Re-compute the value scores with the weight of the largest dimension reduced by ten percentage points and that weight given to the smallest dimension. Report any use case whose decision changes. If a decision depends on the weights, say so in the decision summary; the owner should decide that one by judgement and record why.

## 6. Capacity check

Add one-off cost and scarce-team days for every Fund and Pilot, plus the fix cost for every Prepare. Compare with the envelope the user gave. Count a pilot's scale-up cost as committed when it would be needed inside the same period. Keep a stated reserve if the user gives one.

## 7. Kill criteria

Set at approval, while nobody is yet attached to the result. Each has five parts:

1. **Metric**: the one measure that shows whether the benefit is real, with how it is measured.
2. **Threshold**: a number. Derive it from the user's figures where possible, for example the level at which net benefit falls below the next band down or below zero, and show the arithmetic.
3. **Date**: when the decision is taken, not "end of pilot".
4. **Decider**: one named person, not the sponsor.
5. **Money**: where unspent budget goes.

A second and third metric may be added for quality or safety. A kill criterion with no number, or with the sponsor as decider, does not pass.

## 8. Change log

Any change to the scale lock after the first score is logged: date, what changed, who asked, reason, and the effect on the ranking. Both rankings stay in the appendix.
