# Markdown Studio — ELP preview

**Turn an idea into engineering-grade Markdown.** A provider-neutral, skills-only prototype from Fused Gaming, LLC. No account, remote service, telemetry, external runtime dependencies (except optional Python 3 for checking), or Swarq dependency.

## Try it

- “Turn these notes into a professional engineering blog with an editable diagram.”
- “Build a user journey and architecture decision record from this feature.”
- “Review this README and prepare a shareable technical post.”

## Local testing (not a released plugin)

From the repository root, run:

```sh
python3 -m unittest discover -s plugins/markdown-studio/skills/markdown-studio/scripts -p 'test_*.py'
python3 plugins/markdown-studio/skills/markdown-studio/scripts/check.py plugins/markdown-studio/skills/markdown-studio/examples/article.md
```

Claude Code: in a supported local development environment, use `claude --plugin-dir ./plugins/markdown-studio` and invoke `/markdown-studio:markdown-studio`. Claude skills upload: package the single skills/markdown-studio directory following the host's current upload instructions, only after distribution approval. ChatGPT/Codex: use the portable root plugin.json and a local marketplace entry following official documentation. OpenAI also documents Claude archive conversion for skills-only submissions. No host installation or marketplace submission is asserted.

## Distribution gate

Inherits the repository LICENSE.md and docs/LICENSING.md. Source-available; commercial use is not automatically granted. No release archive, marketplace listing or npm publication until rights review, full license text, clean-host evaluations and owner approval. Public branch review is not a release.

References: https://markdown.org/tools/ ; https://agentskills.io/specification ; https://developers.openai.com/plugins/build/plugins ; https://developers.openai.com/plugins/guides/submit-claude-plugin .

Tracking: ELP-020 (#27); template and rendering dependencies #12–16; validation #18 and #21; licensing and release #8 and #32. This preview does not implement their production acceptance criteria.
