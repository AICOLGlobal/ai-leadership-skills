---
name: board-paper
description: Writes a board paper with resolution wording, a pack entry and draft minute and action-log entries, for one-tier, two-tier and non-profit boards. Use when a matter must go to a board, supervisory board, trustees or a board committee for decision, discussion or noting. To choose between options first, use decision-memo.
license: MIT
metadata:
  author: "AICOL: AI Community of Leaders"
  version: "0.1.0"
  homepage: "https://aicol.org"
---

# Board paper

**Outcome:** one written board paper on `assets/template.md`, with its pack entry, the proposed resolution, and a draft minute and action-log entries for the secretary to complete after the meeting.
**Done when:** the paper has exactly one purpose; a decision paper carries a resolution that can be read and voted on without the rest of the paper; every figure agrees between the first page, the body and the resolution; the body addressed and the route to it match the context file; and the minute is marked as a draft that records no outcome.
**Boundaries:** A written paper, not slides. The skill does not choose between options (`decision-memo`), decide what the law requires of the board, or write the minutes of a meeting that has happened.
**Decision rights:** The agent drafts everything. It asks which body the paper goes to whenever the context file leaves it open, and asks before stating that a prior approval or consultation took place. The sponsor named in the context file signs off the paper; the chair and the secretary own the agenda and the minutes.

## Before you start

Read `.aicol/leadership-context.md`: governing bodies, matters reserved, thresholds, paper deadlines and house style. Follow `references/guardrails.md`.

A board paper has two readers: a member who has twenty minutes before the meeting, and someone reconstructing years later what the board knew and decided. Both are served by the same things: a clear ask, the reasons, and a record that matches.

## Inputs

| Input | If it is missing |
|---|---|
| The matter, and what the board is asked to do about it | Ask; without it there is no paper |
| Which body and which meeting | Take from the context file's calendar; if several bodies could be meant, ask |
| A decision memo, business case or notes with options, figures and risks | Write from what is supplied and mark gaps "not provided"; suggest `decision-memo` if no options were weighed |
| Financial figures by year, and whether they are in the budget | "Not provided", with the finance contact who could confirm; never fill in |
| Prior steps: executive resolution, committee review, consultations | Ask; state only what the user confirms, with dates |
| Any member's interest in the matter | Ask once; record the answer or "not asked of members; for the chair to raise" |

## Procedure

1. **Identify the body and the variant.** From the context file, name the body the paper addresses and choose the one-tier, two-tier or non-profit variant in `references/method.md`. Check: the paper names the body as the organisation does. If the context file is missing, ask which body; do not assume a structure from the country or the legal form.
2. **Fix one purpose: for decision, for discussion or for noting.** Ask what the minutes should say afterwards. "The board approved…" is a decision; "the board discussed and asked management to…" is a discussion; "the board noted…" is noting. Check: one purpose. A paper that needs two is split in two.
3. **Check authority and route.** Is the matter this body's to decide, under the reserved matters or thresholds in the context file? Which steps must come first, and have they happened? Check: the paper states the basis for bringing the matter and the date of each prior step, or says which step is outstanding. A matter below the body's threshold goes for noting or does not go.
4. **Write the resolution first** (decision papers), following the rules in `references/method.md`: what is approved, the amount and currency, limits in value and time, who is authorised to carry it out, conditions, and when the board hears back. Check: the resolution makes sense read alone, and contains no "supports", "endorses the direction" or "takes note with approval". For a discussion paper write two or three questions for the board; for a noting paper write what is noted and why the board needs to know.
5. **Write the first page** so that a member who reads nothing else can vote: purpose, the resolution, the reason in three or four sentences, the financial effect and the main risk.
6. **Background.** Only what a member outside the daily business needs, and how the proposal was developed and challenged before it reached the board. Check: no history that does not bear on the decision.
7. **Options.** Those considered, including not proceeding, with the reason each was set aside. Take them from the decision memo. Check: any dissent recorded in the memo is reported.
8. **Risks.** Of proceeding and of not proceeding, each with a mitigation and an owner.
9. **Financial effect.** By year, split into what is in the approved budget and what is not, with the funding source. Check: recompute every total; the amounts in the resolution, the first page and this section are identical; the finance lead who confirmed them is named or the figures are marked unconfirmed.
10. **Interests, consultation and points for professional review.** Declared interests for the chair's attention; who was consulted and what they said; legal, tax, accounting and employment points flagged for a qualified adviser.
11. **Draft the minute and action-log entries** from `references/method.md`: reported speech, past tense, the key points, the decision and its reasons, the actions. Give each action one office as owner and one calendar date; two offices means two rows, and an action due on an event also gets the latest date for it. Leave the outcome, the vote and any dissent as blanks for the secretary. Check: the draft is headed "Draft for the secretary, to be completed after the meeting" and nowhere states that the board decided, and every action row has one office and a date.
12. **Write the pack entry**: item number, title, purpose, presenter, time, paper reference, in the house numbering.
13. **Final checks.** Check: the paper is within the house length limit (four pages before appendices if there is none), and the paper deadline in the context file can still be met, or the paper says it is late.

## Output

The paper on `assets/template.md`, in the language the context file gives for this body. Then "Sources and assumptions". End with the sponsor who must sign off the paper and the note that the agenda and the minutes belong to the chair and the secretary.

## Gotchas

- **"For decision" with nothing to decide.** A resolution such as "the board supports the proposed direction" approves nothing and authorises no one. If no resolution can be written, the paper is for discussion.
- **A decision travelling as "for noting".** A noted paper that contains a commitment gets cited later as approval. If money, risk or authority changes hands, it is for decision.
- **Two-tier roles reversed.** A paper that asks a supervisory board to "decide to buy" has it managing. In a two-tier structure the management body resolves and the supervisory body approves or withholds approval, as the organisation's own rules set out. A paper sent before the management body has resolved has nothing to approve.
- **Open-ended authority.** "Management is authorised to conclude the contract" without a ceiling, an end date or a named signatory.
- **Three versions of one number** on the first page, in the financial section and in the resolution, usually because one includes tax or contingency.
- **Slides turned into sentences.** Bullet fragments with no reasoning between them. The board needs the argument; write paragraphs.
- **Minutes written as though the meeting were over.** A pre-drafted "the board approved" invites a record of something that did not happen. Draft the discussion points and leave the outcome blank.
- **Actions nobody owns**: "management to consider". Each action has one owner, a date and a result.
- **Volunteers given a staff document.** Trustees who are unpaid and meet quarterly need the link to the organisation's purposes, the effect on restricted or designated funds, and a first page that stands alone.
- **Interests left unasked.** The paper is the last convenient moment to tell the chair that a member has an interest. What follows from it is for the chair, not the agent.
- **Assuming a venture-backed company's board.** Investor directors, runway and growth metrics are one setting among many. Take the body, its concerns and its vocabulary from the context file.

## Hand-offs

- From `decision-memo`: the decision sentence, options with reasons for rejection, financial effect by year, risks, dissent, recommendation and the date of the executive resolution.
- From `strategy-document`, `ai-strategy-and-roadmap`, `ai-risk-register`, `ai-vendor-evaluation`, `ai-agent-rollout-plan`, `org-design` and `quarterly-business-review`: the finished artefact becomes an appendix; this skill writes the paper that puts it before the board, with the purpose that fits.
- To `change-communication`: a decision that affects people, once the board has taken it, with the date from which it may be communicated.
- To `okr-and-operating-cadence`: actions from the action log that need tracking in the management rhythm.
- From `leadership-setup`: the context file. If the body, its reserved matters or its paper deadline are missing there, run it first or mark the paper provisional.

## Reference files

- `references/method.md`: load at step 1 for the variants, at step 4 for resolution wording and at step 11 for minutes and the action log.
- `references/interview.md`: load before asking the first question.
- `references/guardrails.md`: load at the start.
- `references/sources.md`: load when a user asks where a practice comes from.
- `assets/template.md`: load at step 2.
- `examples/worked-example.md`: load before writing, to compare depth and tone.
