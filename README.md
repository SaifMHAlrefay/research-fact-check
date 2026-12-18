# Research & Fact-Check

**Verify claims, sources, studies, statistics, images and AI answers with lateral reading, evidence hierarchies and written verdicts.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Research). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

## What's inside

```
research-fact-check/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/ai-content-checks.md` | Checking AI-generated content |
| `references/evidence-hierarchy.md` | Evidence hierarchy |
| `references/sift-method.md` | SIFT and lateral reading |
| `references/sources.md` | Sources |
| `references/statistics-traps.md` | Statistics traps in claims |
| `references/verdict-template.md` | Verdict template |

| Script | What it does |
|---|---|
| `scripts/bayes_check.py` | Chance that a positive (or negative) result is correct, from prevalence and test accuracy. |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/research-fact-check ~/.claude/skills/research-fact-check
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/research-fact-check .claude/skills/research-fact-check
```

**Claude.ai / Claude desktop app**: download [`dist/research-fact-check.skill`](dist/research-fact-check.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Is this WhatsApp forward about a new UAE fine true?

> This article says a supplement cuts risk by 50% — what does the study actually show?

> Check these five citations an AI gave me.

> Is this photo real or AI-generated?

> What's the original source of this statistic?

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
