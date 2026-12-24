# AI risk register: [organisation]

Register date [date]. Register owner [name, role]. Status: draft for approval.
[If the context file is missing: **Provisional: organisation context missing**]

This is a management register. It is not a legal classification of any system and not an audit against any standard.

## Board summary

**Position.** [n] AI systems: [n] live, [n] vendor-embedded, [n] pilot, [n] planned, [n] staff use. [n] risks, of which [n] at or above tolerance ([n] on live systems, [n] pre-deployment).

**Movement since [last review date, or "first register"].** [New, closed, rating changes.]

**At or above tolerance**

| ID | Risk in one line | Stage | Current | Owner | Treatment and date |
|---|---|---|---|---|---|
| [R-00] | [line] | [stage] | [rating] | [name, role] | [treatment, date] |

**Overdue actions.** [List, or "none".]

**Acceptances in force.** [ID, acceptor, date, expiry; or "none".]

**Legal classification.** [Systems with open status, legal owner, due date.]

**Decisions requested.** [Numbered, each with who decides and by when.]

## 1. Scale and tolerance

| | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Likelihood | [anchor] | [anchor] | [anchor] | [anchor] | [anchor] |
| Impact | [anchor] | [anchor] | [anchor] | [anchor] | [anchor] |

Rating = likelihood × impact. Tolerance: [threshold and what it triggers]. Review cadence: [by rating band]. Source: [enterprise risk policy, date; or "interim scale agreed with [name] on [date]"].

## 2. AI system inventory

| System | Purpose | Stage | Business owner | Supplier | Data | Acts without approval? | Touches individuals, customers, regulated or safety process? |
|---|---|---|---|---|---|---|---|
| [name] | [purpose] | [stage] | [name, role] | [supplier or "internal"] | [data] | [what] | [which] |

## 3. Register

| ID | System | Risk statement (cause, event, consequence) | AI RMF function | Generative AI risk area | ISO/IEC 42001 ref. (from your copy) | Inherent L×I | Controls operating today (evidence) | Current L×I | Treatment and actions (action owner, due) | Target L×I | Risk owner | Review date | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [R-00] | [system] | Because [cause], [event] could happen, leading to [consequence]. | [Govern/Map/Measure/Manage] | [title or blank] | [blank unless supplied] | [l×i=n] | [control (evidence), or "none"] | [l×i=n] | [Reduce/Avoid/Transfer/Accept: actions] | [l×i=n] | [name, role] | [date] | [where the entry came from] |

## 4. Acceptances

| ID | Accepted by (name, role, authority) | Date | Reason | Expires |
|---|---|---|---|---|
| [R-00] | | | | |

## 5. Legal classification log

| System | Why it is on this log | Status | Legal owner | Due or completed | Result as recorded by the legal owner (document reference) |
|---|---|---|---|---|---|
| [system] | [touches individuals / safety / regulated process / raised by name] | [Not assessed / Classification needed / Classified by legal] | [name, role] | [date] | [blank unless classified] |

## 6. Coverage check

| By function | Govern | Map | Measure | Manage |
|---|---|---|---|---|
| Entries | [n] | [n] | [n] | [n] |

By owner: [name: n; ...]. By system: [system: n; ...].

Findings: [functions or live systems with no entries; owners with more than a third; or "none"].

## Sources and assumptions

- Material used: [documents, interviews, dates].
- Not supplied: [for example vendor evaluation, incident log, ISO/IEC 42001 text].
- Controls taken as operating on the user's statement, without evidence seen: [list].
- Assumptions accepted under "go with your recommendations": [list].

**Approval:** [register owner, role] approves the register. [Executive sponsor, role] approves the board summary and takes the decisions requested to [forum]. Legal classification is recorded only by [legal owner, role].
