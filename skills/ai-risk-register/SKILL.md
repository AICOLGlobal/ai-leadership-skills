---
name: ai-risk-register
description: Builds a leader's AI risk register with a named owner, treatment and review date for each risk, plus a one-page board summary, mapped to the NIST AI RMF functions and to ISO/IEC 42001. Use when a leader asks for an AI risk register, an AI risk review or a board report on AI risk. For supplier due diligence use ai-vendor-evaluation.
license: MIT
metadata:
  author: "AICOL: AI Community of Leaders"
  version: "0.1.0"
  homepage: "https://aicol.org"
---

# AI risk register

**Outcome:** an AI risk register (system inventory, risk entries, legal classification log) and a one-page board summary.
**Done when:** every AI system in the inventory has at least one entry or a stated reason for none; every entry passes the six entry tests; every acceptance has a named acceptor and an expiry; the board summary's counts match the register.
**Boundaries:** a management register. It does not classify systems under the EU AI Act or any other law, give legal advice, audit a management system against ISO/IEC 42001, or assess a supplier (ai-vendor-evaluation). Where a system may fall under the Act, the register records that classification is needed and who owns it.
**Decision rights:** the agent drafts risk statements, proposes ratings on the organisation's scale and applies the tests. The user confirms ratings and names owners. Only a named person with authority accepts a risk. The register owner approves the register; the executive sponsor approves the board summary.

## Before you start

Read `.aicol/leadership-context.md` and follow `references/guardrails.md`. Load `references/method.md`.

## Inputs

| Input | If missing |
|---|---|
| List of AI systems in use or planned, including AI features inside purchased software and staff use of public tools | Build the inventory first with the user, using the four inventory questions in `references/method.md`. Do not write risk entries for systems that are not listed |
| The organisation's risk rating scale and tolerance threshold | Ask for the enterprise risk scale. If there is none, propose the plain 5 × 5 scale in the method with impact anchors left for the user to fill, and mark it "interim scale" |
| For each system: purpose, users, data, what it can do without a person, supplier, business owner | Ask. Record "not provided" and add a register entry for the gap itself when the business owner is unknown |
| Existing controls, with evidence that they operate | Treat a control with no evidence as planned, not existing |
| Outputs of ai-use-case-prioritisation (tiers), ai-vendor-evaluation (findings), incident records | Continue without; note which were not supplied |
| The organisation's copy of ISO/IEC 42001, if it wants clause references | Leave the ISO/IEC 42001 reference column blank. Never fill clause or control numbers from memory |
| Legal owner for classification questions | Ask for the name. Without one, record "classification owner: not appointed" as a risk entry owned by the executive sponsor |

## Procedure

1. **Settle the inventory.** List every AI system with stage (planned, pilot, live, vendor-embedded, staff use), business owner and whether it touches individuals, customers or regulated processes. *Check: each system has a stage and a business owner or "not provided".*
2. **Fix the scale and tolerance** before rating anything, and record them at the top of the register. *Check: likelihood and impact anchors and the tolerance threshold are written down with their source.*
3. **Identify risks system by system**, using the prompt list in `references/method.md`. Write each as cause, event, consequence. Add organisation-level risks that belong to no single system. *Check: every statement names an event that could be observed; none is a topic such as "bias" or "security".*
4. **Tag each entry** with the AI RMF function where the gap sits (Govern, Map, Measure or Manage), and for generative AI systems the risk category from the Generative AI Profile where one fits. *Check: one primary function per entry.*
5. **Rate three times**: inherent, current, target. The current rating reflects only controls operating today, with evidence. Controls that are planned move the target, not the current rating. *Check: current ≤ inherent; target ≤ current; every difference is explained by a named control.*
6. **Choose a treatment** for each entry: reduce, avoid, transfer or accept, with actions, action owner and due date. *Check: every entry at or above tolerance has either dated actions or a recorded acceptance.*
7. **Name the risk owner**: one person, by name and role, who has authority over the process or budget where the risk sits. Ask the user; do not assign. *Check: no entry is owned by a team, a committee or "IT"; flag any person who owns more than a third of the entries.*
8. **Set the review date** from the current rating, using the cadence the organisation gave or the default in the method. *Check: no review date is blank or in the past, and entries with different ratings do not all share one date. If a supplied register has one date throughout, say so in the findings.*
9. **Record the legal classification status** for every system that touches individuals, safety or a regulated process, or that anyone thinks may be in scope: "classification needed" with the legal owner and a due date, or the result exactly as the legal owner recorded it. Write no classification of your own, and take no category or date from memory. If the user asks you to classify the systems, or to add the Act's deadlines, do not give a "proposed" category or a date from `references/sources.md`. Explain that a category is a legal conclusion that depends on facts and exceptions the legal owner has to weigh, and that it would not show compliance. Deliver the log with every status open, plus the facts and questions the legal owner needs for each system. *Check: each such system has a status, an owner and a date.*
10. **Run the coverage check**: count entries by function, by owner and by system. A function with no entries, or a live system with none, is a finding to state. *Check: the three counts are in the register and each anomaly is explained or flagged.*
11. **Write the board summary** last, from the register: position, what moved, what is above tolerance, overdue actions, acceptances, classification status, decisions requested. *Check: every number on the summary can be recounted from the register.*

## Output

The register and board summary on `assets/template.md`: board summary first, then inventory, register, classification log, coverage check and "Sources and assumptions", ending with who approves what. `examples/worked-example.md` shows a finished one.

## Gotchas

- **Every risk owned by "IT" or the AI team.** The owner is whoever runs the process that would be hurt. If customer service sends the replies, customer service owns the risk of a wrong reply.
- **Topics instead of risks.** "Hallucination: high" cannot be treated or reviewed. Ask what would happen, to whom, and what it would cost.
- **Planned controls lowering today's rating.** The register shows green because the mitigation is on a slide. Evidence of operation or it does not count.
- **The inventory misses what nobody bought as AI.** Features switched on inside existing software and staff use of public tools are where registers are usually blind. Ask about both by name.
- **Legal classification written into the register by whoever drafted it.** A confident "limited risk" in a management register gets repeated to the board as fact. Status and owner only.
- **Acceptance with no acceptor.** "Accepted" in a status column, entered by the register's author. An acceptance needs a name, authority, date and expiry.
- **Everything rated medium.** A register where no entry is above tolerance and none is low usually reflects reluctance, not assessment. Check the spread and ask about the top three.
- **The board summary softens the register.** Counts are rounded down, "above tolerance" becomes "being monitored". The summary uses the register's words and numbers.
- **Review dates all on the same day a year out.** Review follows rating; a risk above tolerance is not left for twelve months. When a supplied register has this, report it as a finding before correcting the dates.

## Hand-offs

- **ai-vendor-evaluation** passes its findings in: each open finding becomes or updates an entry, with the supplier named in the cause.
- **ai-use-case-prioritisation** passes in every tier 1 and tier 2 use case with its trigger and classification owner.
- **ai-agent-rollout-plan** takes the entries for the agent's system by ID and returns new risks found in the pilot.
- **board-paper** takes the board summary and the decisions requested.
- **ai-strategy-and-roadmap** takes the Govern-function entries as governance gaps.
- **decision-memo** takes any risk acceptance that needs a formal decision record.

## Reference files

- `references/method.md`: load at the start. Inventory questions, entry tests, prompt list, rating and review rules, framework mapping, board summary rules.
- `references/guardrails.md`: load at the start.
- `references/interview.md`: load before the first question to the user.
- `references/sources.md`: load at step 4 and step 9, and whenever the user asks what a framework or the Act says. It records exactly what was read and what was not.
- `assets/template.md`: load when drafting.
- `examples/worked-example.md`: load when unsure how a risk statement, a rating explanation or the board summary should read.
