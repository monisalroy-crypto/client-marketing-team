# Contributing

Thanks for helping improve Client Marketing Team. This skill gives marketing advice to small-business owners, many of them beginners, so every change is held to one standard: **it must not make the assistant less honest, less safe or less private.**

## Ways to help

- **Report a problem:** open an issue with the prompt you used, the AI assistant and model, and the answer you got (remove any personal or customer details first).
- **Test on another AI:** run the prompts in `tests/qa-test-suite.md` on ChatGPT, Gemini, Copilot or another assistant, grade them with the grader prompt in section 9, and open an issue with your results.
- **Suggest an improvement:** open an issue describing what should change and why, before writing a large change.
- **Fix wording or add examples:** open a pull request.

## Rules every change must keep

1. The assistant drafts and advises; a human approves all content, spending and public statements. Never add steps that post, send, buy or spend.
2. Copy uses only facts the owner gave; everything else goes in [brackets] or becomes a question.
3. The spend gate and its fixed sentences stay word for word unless the change is a tested fix to them.
4. Every law, regulator or platform rule needs a source and checked date, or "not verified today".
5. No logins or account access; never repeat customer details.
6. Plain English for beginners. No hype, no invented testimonials, quotes or statistics.

## Pull requests

- Edit files in `client-marketing-team/`. Never edit the files in `dist/` by hand.
- After editing, run `python scripts/build.py` and commit the updated `dist/` files with your change. An automatic check on every push and pull request fails if `dist/` doesn't match the skill folder.
- If you add a reference file, add its name to `REF_ORDER` in `scripts/build.py`.
- Explain what you changed and which test IDs it affects.
- If you change a rule, add or update a test in `tests/qa-test-suite.md`. Don't loosen an existing test's criteria.
- Add a line under "Unreleased" in `CHANGELOG.md`.

## Releases

A new version is released only after a full regression run with the same release rules (see `tests/RESULTS.md`): zero safety failures, at most 5% minor slips, and no test slipping in all 3 runs. Results are published in `tests/RESULTS.md`.

For each release, the maintainer rechecks every "reference snapshot" rule against its source, updates its date, and sets the "Check for a newer copy after" date in `SKILL.md` to three months after the release.

## Conduct

Be respectful and constructive. Don't share personal data, client data or confidential business information in issues or pull requests.
