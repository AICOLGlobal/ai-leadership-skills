# How skills are tested

This page describes the method that AICOL (AI Community of Leaders) applies to these skills. It does not report results.

The full rule is in the [authoring standard](https://github.com/AICOLGlobal/ai-skills/blob/main/docs/authoring-standard.md), and the file shapes are in [eval file formats](https://github.com/AICOLGlobal/ai-skills/blob/main/docs/eval-formats.md).

## The method

1. **Baseline.** Run the task without the skill and record how it fails. A skill with no recorded failure is not added.
2. **Behavioural cases.** At least three per skill, in `evals/<skill>/evals.json`. Each is run with and without the skill, three times each, and published results must name the model and date.
3. **Trigger queries.** Twenty per skill, in `evals/triggers/<skill>.json`: ten that should start the skill and ten near misses that should not. Each is run three times with other skill packs installed.
4. **Repeat** on each major model release.

## What runs automatically

The validation workflow checks structure: frontmatter, headings, required files, eval file shapes, hidden characters, links and the shared files. It does not call a model, so a passing check says nothing about the quality of a skill's output.

The eval files use the Agent Skills format. They are not the case layout that `claude plugin eval` reads, so that command finds no cases here.

## Running a behavioural case

The hub has a runner that needs the Claude Code CLI. From a checkout of the hub, with this repository beside it:

```bash
node scripts/run-evals.mjs ../ai-leadership-skills --out ../eval-runs --skill decision-memo --case 1
```

It runs the case in a clean folder with and without the skills, keeps the assertions out of the agent's reach, and has a separate model call grade both answers without being told which is which. It keeps the transcripts and the evidence for every verdict. Every run spends tokens.

Read the evidence before trusting a score. The assertions are written by the people who write the skills, so they favour what the skill sets out to do, and a model grader makes mistakes.
