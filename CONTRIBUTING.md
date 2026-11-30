# Contributing to Prompto

Thanks for helping make prompts better for everyone! 🎼

**Good contributions**
- A technique missing from `skills/prompto/references/techniques.md` (include *why* it works and when *not* to use it)
- A test case in `skills/prompto/evals/` that catches a real failure
- Clearer wording anywhere. Shorter is usually better.

**Before opening a PR**
1. Edit onboarding only in `skills/prompto-onboarding/SKILL.md`; the copy in `references/` is generated.
2. Run `python3 scripts/build_release.py`. It syncs, validates and rebuilds `dist/`.
3. Keep `SKILL.md` lean (under 500 lines) and explain the reasoning behind instructions rather than adding MUSTs.

Questions or ideas: open an issue.
