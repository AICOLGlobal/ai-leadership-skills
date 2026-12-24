# Contributing

Thank you for helping to improve these AICOL (AI Community of Leaders) skills.

## Start from an observed failure

A change to a skill needs a failure seen in a real session: what you asked, what the agent did, and what it should have done. Remove names, figures and anything confidential before you share it. Open a [skill failure report](https://github.com/AICOLGlobal/ai-leadership-skills/issues/new/choose) first.

Suggestions without a failure behind them usually add length without changing what the agent does, so we do not merge them.

## Making a change

1. Read the [authoring standard](https://github.com/AICOLGlobal/ai-skills/blob/main/docs/authoring-standard.md) and [SCOPE.md](SCOPE.md).
2. Change the smallest thing that fixes the failure. Add an eval case that would have caught it.
3. Bump `metadata.version` in the skill and add a line to [CHANGELOG.md](CHANGELOG.md).
4. Do not edit `references/guardrails.md` or `references/interview.md`. They are generated from the hub; propose changes there.
5. Run the checks with a copy of the hub beside this repository:

```bash
node ../ai-skills/scripts/validate-skills.mjs .
node ../ai-skills/scripts/sync-shared.mjs . --check
```

6. Open a pull request and fill in the template.

Write in British English, in plain words. Cite a source for every framework, standard or statute, fetched from its owner's page. Do not copy text from material without a licence that allows it.

By contributing you agree that your contribution is licensed under the [MIT licence](LICENSE). Everyone taking part follows the [code of conduct](CODE_OF_CONDUCT.md).
