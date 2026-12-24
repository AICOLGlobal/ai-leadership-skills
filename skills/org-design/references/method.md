# Method

Sources are listed in [sources.md](sources.md). Tests and patterns not attributed to a source are AICOL's own working rules.

## Definitions used in the paper

| Term | Definition here |
|---|---|
| Position | One row of the export after the treatment rules are applied |
| Span | The number of positions that report directly to a position. Reported only for positions that have at least one |
| Layer | The number of positions on the reporting chain from the top to a position, counting the top as layer 1 |
| Single-report position | A position with exactly one direct report |

State these in the paper. Other organisations count the top as layer 0 or include positions with no reports in the mean; figures are not comparable until the convention matches.

## Treatment rules to agree before computing

| Question | Why it changes the figures | Recommended default to offer |
|---|---|---|
| Does an id stand for a person or a position? | Double roles and vacancies | Position |
| Vacancies | A vacant manager position orphans its team if left out | Keep in |
| Contractors and agency staff | They add to spans without appearing in headcount | Leave out, and show the count |
| Assistants | They add one to an executive's span | Keep in, and say so |
| Dotted or second reporting lines | The script reads one manager per row | Use the solid line; list dotted lines separately |
| Minimum group size for reporting | Small groups identify people | The user's figure; ask |

## The script

`scripts/spans_layers.py` reads the columns named on the command line and prints counts: rows, data issues, positions per layer, the distribution of spans, and a table per unit. It prints no ids or names. `--narrow` and `--wide` take the organisation's thresholds; without them no position is labelled either. `--min-group` suppresses small units.

Reconcile before reading anything: rows read = positions analysed + rows left out by type + duplicates + blank ids.

## Patterns to look for

Each pattern is a prompt for a question, never a conclusion.

| Pattern in the figures | Question to put to the accountable executive |
|---|---|
| Single-report positions, especially one above another | What does each of the two positions decide that the other does not? |
| A layer where every position has direct reports and few have decisions of their own | Which decisions are taken at this layer, and which only pass through? |
| Different spans for the same kind of work in different units or countries | Is the difference intended (work, regulation, geography, shift pattern), or inherited? |
| One unit much deeper than the others | What does the extra depth give that unit's customers? |
| A very wide span at one position | What do those reports need from their manager, and do they get it? |
| Several tops, loops, orphans | Is this the structure or the data? |

Compare like with like: units doing similar work, or the same unit over time. Where the user gives thresholds, apply them and say whose they are. Never supply a typical or ideal span.

## Design criteria

Derive four to six criteria from the problem statement and the strategy, such as time from customer request to decision, clarity of accountability for a result, cost of management positions (only with figures supplied), ability to move people between sites, and room to develop managers. The user sets weights that total 100 before any option is drawn, and the date is recorded. If weights change after options are scored, log the change and rescore every option.

Structure is one of several things that must fit together. Jay Galbraith's Star Model™ names five design policies (strategy, structure, processes, rewards and people) and holds that they must be aligned with one another. For each option, write what would have to change in the other four for the structure to work. An option that needs a change nobody will make is weaker than its score.

## Scoring options

Score each option 1 to 5 per criterion, with one line of reasoning tied to a figure or a stated fact. Weighted total = sum of score x weight / 100. Always include the current structure with adjustments, so that the cost of moving is visible. If two options are within a few points, say that the scores do not separate them and name what would.

## Decision rights

Use RAPID®, Bain & Company's decision-rights tool. In Bain's description the roles are: Recommend (drives the process and develops the recommendation; one per decision), Agree (must be satisfied the recommendation is workable; assigned sparingly), Perform (carries the decision out), Input (provides expertise or is affected) and Decide (makes the decision and commits the organisation; one per decision).

Tests for each row:

1. One decider. If a group decides, write how: majority, or the chair's call.
2. One recommender.
3. Each "agree" has a reason, for example a legal or safety duty. An "agree" with no reason becomes "input".
4. The decider sits where the information is and where the result is accounted for. If those are different places, the row is a design finding.
5. Roles are positions or bodies, never names.

Choose the rows from decisions that are disputed today or that cross a boundary the new structure creates. Bain's own advice is to start with the decisions that matter most or recur most.

## Consultation gate

The agent does not state what any country's law requires. It collects the facts an adviser needs and holds the plan to the answers.

Gate table, one row per country or legal entity affected:

| Field | Content |
|---|---|
| Employees affected | Count by unit, from the mapping |
| Representation body | As in the context file: works council, trade union, staff representatives, European Works Council, none, unknown |
| Collective or works agreement touching restructuring | Yes, no, unknown; its name |
| Must information or consultation come before the decision is final? | The adviser's answer, with date. Until then: "to be confirmed" |
| What may be said to whom before it is complete? | The adviser's answer |
| Who leads the consultation | Role |

Background for the conversation with the adviser, not advice: Directive 2002/14/EC sets a general EU framework for informing and consulting employees. It defines consultation as an exchange of views and dialogue between employees' representatives and the employer, lists decisions likely to lead to substantial changes in work organisation or in contractual relations among the subjects, and says consultation takes place with timing, method and content that are appropriate and with a view to reaching agreement on such decisions. Each Member State sets its own practical arrangements and many go further; countries outside the EU have their own rules. Other rules may apply as well, for example on collective redundancies or transfers. Which apply, and when, is the adviser's question.

While the gate is open, every statement about the future structure is written as a proposal.

## Transition plan

- **Position mapping**: for each unit, the count of positions unchanged, changed (reporting line, scope or grade), new, and proposed to end. Totals must equal the before and after counts. Counts only; where a unit's count falls below the minimum group size, merge it with its parent unit.
- **Circulation**: positions in the top layers are identifiable by title. Until the gate closes, the paper goes only to the approvers and the adviser; record the list.
- **Matching people to positions**: name the owner (the HR lead) and note that the method is set with the adviser. Nothing more.
- **Phases**: consultation, decision, announcement (handed to change-communication), move, review. Dates from the user; a phase with no date is "date not provided".
- **Readiness list for the move date**: reporting lines in the HR system, approval limits and delegations, cost centres, system access, meeting memberships, customer contacts.
- **Risks**: loss of knowledge held in positions proposed to end, spans that grow past what the receiving managers can carry, decisions with no owner during the move.
- **Measures and review**: two or three measures tied to the problem statement, with baseline from the user and a review date.
