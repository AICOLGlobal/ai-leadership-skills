# Installing AICOL leadership skills

AICOL (AI Community of Leaders) publishes these skills in the Agent Skills format, so one copy serves several tools. Run `leadership-setup` first: it records your organisation's context for the other skills.

## Claude Code

Through the AICOL marketplace:

```
/plugin marketplace add AICOLGlobal/ai-skills
/plugin install ai-leadership-skills@aicol
```

Or directly from this repository, without the hub:

```
/plugin marketplace add AICOLGlobal/ai-leadership-skills
/plugin install ai-leadership-skills@aicol-leadership
```

Use one of the two, not both.

## Skills CLI

```bash
npx skills add AICOLGlobal/ai-leadership-skills
```

Add `--list` to see the skills without installing, or `--skill decision-memo` to install one.

## GitHub CLI

This needs a version of `gh` that includes the `gh skill` command. Pin a release tag so that the files do not change under you:

```bash
gh skill install AICOLGlobal/ai-leadership-skills decision-memo --pin v0.1.0
```

Add `--agent claude-code` or another agent name to choose where it goes. The tag `v0.1.0` exists once the first release is published.

## Gemini CLI

Install one skill at a time:

```bash
gemini skills install https://github.com/AICOLGlobal/ai-leadership-skills.git --path skills/decision-memo
```

Gemini CLI asks you to confirm before it installs.

## claude.ai

Zip one skill folder, so that the folder itself is at the top of the archive:

```bash
git clone https://github.com/AICOLGlobal/ai-leadership-skills.git
cd ai-leadership-skills/skills
zip -r decision-memo.zip decision-memo
```

In claude.ai, open **Plugins**, choose **Add**, then **Upload plugin**, and select the zip file. If your sidebar shows **Customize** instead, go to **Customize > Skills** and upload it there. Skills need code execution to be switched on, and an organisation's administrator may restrict uploads. See [Anthropic's help article](https://support.claude.com/en/articles/12512180-use-skills-in-claude) for the current steps.

There is no file system to hold the context file in a chat, so upload the file that `leadership-setup` produces along with your material.
