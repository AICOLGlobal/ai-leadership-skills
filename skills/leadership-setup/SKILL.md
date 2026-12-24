---
name: leadership-setup
description: Builds the organisation's leadership context file (.aicol/leadership-context.md) from its real governance documents and a short interview. Use when starting with these skills, when the context file is missing, has placeholders or is past its review date, or when board structure, decision rights or AI governance change. To write a deliverable, use the skill for that artefact.
license: MIT
metadata:
  author: "AICOL: AI Community of Leaders"
  version: "0.1.0"
  homepage: "https://aicol.org"
---

# Leadership setup

**Outcome:** `.aicol/leadership-context.md`, a versioned and dated record of how this organisation is governed and how it decides, built on `assets/template.md`.
**Done when:** every field holds a sourced fact, "not provided" or "not applicable" with the reason; no placeholder remains; the question about where practice differs from policy has been asked for each area; and the named owner has confirmed the summary.
**Boundaries:** The file records how the organisation is governed. It does not say how it should be governed, interpret the law, or write policies. It holds office holders' names and roles and no other personal data.
**Decision rights:** The agent decides how to summarise and where a fact belongs. It asks whenever two sources disagree and whenever a fact is not in the documents. The owner named in the file (usually the board secretary, company secretary or chief of staff) approves it.

## Before you start

This skill writes the context file, so a missing file is the normal starting point. If a file exists, work in update mode: read it, keep what still holds, and record every change in the change log. Follow `references/guardrails.md`.

Every other skill in this repository trusts this file without re-checking it. An error here is repeated in every board paper and memo that follows, which is why each entry carries its source.

## Inputs

Ask for these as files or pasted text. Work with what arrives; do not hold the setup for a complete set.

| Input | If it is missing |
|---|---|
| Articles of association, statutes or governing document | Record legal form and bodies from the interview, tagged "stated by [role]" |
| Rules of procedure, schedule of reserved matters, delegation of authority or signature rules | Decision rights section says "not provided"; ask for the three thresholds in step 5 |
| Organisation chart | Record the top two levels from the interview |
| Board and committee calendar, with paper deadlines | Ask for the next meeting date and the deadline only |
| Current strategy and annual plan or budget (titles, dates and owners are enough) | "Not provided" |
| AI policy, list of approved AI tools, any AI register or committee terms | Record what the interviewee states exists, and that the document was not seen |
| One recent board paper and one set of minutes, as style samples | House style section is filled from the interview |

## Procedure

1. **Choose the mode.** Look for `.aicol/leadership-context.md`. Create if absent; update if present. Check: you can state the mode and, for an update, the current version number.
2. **Take an inventory.** List each document with its title, date, owner and what it covers. An undated document is recorded as "undated" and ranks below a dated one. Check: every document supplied is in the inventory.
3. **Extract before asking.** Fill the template from the documents, tagging each entry with document and section. Check: no entry lacks a source tag.
4. **Establish the board structure from the documents.** Do not infer it from the legal form's name or the country; `references/method.md` gives the structures and the questions that tell them apart. Record each body under the name the organisation uses, in its own language, with a plain English gloss. Check: for each body you have who sits on it, who appoints them, what it decides or approves, how often it meets and who acts as its secretary, or "not provided" for each gap.
5. **Build the decision-rights table.** One row per decision type: who proposes, who must agree or be consulted, who decides, the threshold and the source. Check: every threshold states its currency, whether it applies per transaction, per year or over a contract's life, and where a body's approval is a condition. If no document gives thresholds, ask for three: the largest commitment one executive may sign alone, the level at which the full executive body decides, and the level at which the board must approve.
6. **Record the calendar.** Financial year, planning and budget cycle, board and committee dates for the next twelve months, paper deadlines and fixed reporting dates. Check: each date is given or "not provided".
7. **Record AI governance as it exists.** Policy and its date, accountable owner or committee, approved tools, data that may and may not be used with them, how a new AI use is approved, any register, and any framework or standard the organisation says it has adopted, named as the organisation names it. Check: each item is "exists, seen", "exists, not seen (stated by [role])", or "does not exist (stated by [role])".
8. **Record house style.** Working languages, number and currency format, paper numbering, length limits, and what a board paper and a minute look like here, taken from the samples.
9. **Interview for the rest**, following `references/interview.md`. Then ask the question no document answers, once for each of approvals, who really decides, paper deadlines and AI tool use: "Where does what happens differ from the written rule?" Record each answer as stated, with role and date, in neutral words. Do not resolve it or judge it. Check: each of the four areas has an answer, even if the answer is "none reported by [role]".
10. **Resolve contradictions with the user.** Where two documents disagree, or a document and the interview disagree, show both with their dates and ask which governs. Record both and the answer. Check: no contradiction was settled by the agent alone.
11. **Write the file.** Version 1.0 for a first file; raise the minor number for each update and the major number when the board structure or decision rights change. Set the date, the next review date (recommend six months, or the next change in governance if sooner) and the change log. Check: a search of the file for `[` and `TBD` finds nothing.
12. **Confirm.** Read back to the owner, in a few lines, what the other skills will rely on: the structure, the three thresholds, who approves board papers, and the divergences recorded. Record who confirmed and when. Until then the file carries "Unconfirmed draft" at the top.

## Output

The context file on `assets/template.md`, saved to `.aicol/leadership-context.md` or returned as a file where there is no file system. Then "Sources and assumptions": the document inventory, what was asked for and not received, and every entry that rests on a statement and not on a document.

## Gotchas

- **Structure guessed from the label.** A private company may have a supervisory board with approval rights; an "advisory board" may approve budgets in one company and only advise in another; a subsidiary's board may meet on paper while approvals sit with the parent. Record powers from the articles and rules, never from the body's name.
- **Reporting lines mistaken for decision rights.** An organisation chart shows who reports to whom. It does not show who may commit the organisation to what.
- **Superseded thresholds.** Rules of procedure are amended by later resolutions that nobody attaches. Ask whether the version supplied is current and record its date.
- **"None" written for "not seen".** "No AI policy exists (stated by the chief of staff)" and "AI policy not provided" lead other skills to different conclusions. Keep them apart.
- **One person's account recorded as policy.** An interviewee describes practice as they see it. Tag it with their role.
- **Which entity.** In a group, say which legal entity the file describes and which rules come from the parent. A file that mixes two entities' thresholds is worse than none.
- **Divergence written as an accusation.** The file is read widely. "Commitments up to about €500,000 are approved by e-mail and ratified at the next meeting (stated by the CFO)" is a fact; "the CFO bypasses the rules" is a judgement the agent has no standing to make.
- **A stale file.** If the review date has passed, say so before any other skill relies on it.

## Hand-offs

All twelve other skills read this file. The sections they lean on most:

- `board-paper`: governing bodies, reserved matters, paper deadlines, house style.
- `decision-memo`, `ai-vendor-evaluation`, `ai-use-case-prioritisation`: decision rights and thresholds.
- `quarterly-business-review`, `okr-and-operating-cadence`: the calendar and the plans in force.
- `strategy-document`, `ai-strategy-and-roadmap`: strategy in force and who develops and approves it.
- `ai-risk-register`, `ai-agent-rollout-plan`: AI governance in place and the divergences recorded for AI tool use.
- `org-design`, `change-communication`: governing bodies, employee representation where the documents record it, and working languages.

## Reference files

- `references/method.md`: load at step 4 for the board structures, at step 5 for the decision-rights table, and at step 9 for the question bank.
- `references/interview.md`: load before asking the first question.
- `references/guardrails.md`: load at the start.
- `references/sources.md`: load when a user asks where a statement about board structures comes from.
- `assets/template.md`: load at step 3.
- `examples/worked-example.md`: load at step 11 to compare depth and tone.
