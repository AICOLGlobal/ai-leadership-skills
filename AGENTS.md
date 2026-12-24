# Instructions for agents

This repository holds AICOL (AI Community of Leaders) agent skills. Read `CONTRIBUTING.md`, `SCOPE.md` and the [authoring standard](https://github.com/AICOLGlobal/ai-skills/blob/main/docs/authoring-standard.md) before you change anything.

## Layout

- `skills/<name>/`: one skill per folder, self-contained
- `evals/<name>/evals.json` and `evals/triggers/<name>.json`: tests, kept outside the skills
- `.claude-plugin/`: plugin and marketplace manifests

## Rules

- A skill change needs an observed failure. Ask for it if you have not been given one.
- Never edit `references/guardrails.md` or `references/interview.md` here.
- Never invent a source, figure, quotation or test result. Fetch a source before citing it.
- Use British English and the standard's headings and frontmatter fields.
- A skill never points outside its own folder.
- Do not commit, push or open a pull request unless the user asks.

## Checks

```bash
node ../ai-skills/scripts/validate-skills.mjs .
node ../ai-skills/scripts/sync-shared.mjs . --check
claude plugin validate . --strict
```
