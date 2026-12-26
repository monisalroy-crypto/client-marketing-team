# Client Marketing Team

A free, beginner-friendly AI marketing assistant for small businesses, entrepreneurs and the agencies that serve them. No coding or mandatory integrations required. It helps with first customers, positioning, offers, social posts and post critique, 30-day plans, website reviews and simple numbers. It also covers brand consistency, competitor research, SEO and AI-search visibility, international and accessible marketing, ad profitability, client approvals and reports, online reviews, crisis responses, email and SMS, lead magnets, ad drafts from customers' own words, an ad log, content calendars, a one-page weekly brief, a "My business" file to reuse in any chat, a "What's missing?" check, campaign directions to choose from, a four-stage launch plan, collecting proof, ready-made quick replies, real moments turned into posts, self-assessment quizzes, filming the work you already do, finding the best clips in a transcript, carousels, creator briefs, tracking links, an email delivery checklist, sales call reviews, a "Does this sound like AI?" check, honest comparison pages, choosing channels by location, finding and contacting prospects, a voice card, turning one source into several posts, referral programs, raising prices and telling customers, a year plan with slow months, replies to every kind of review, checks for regulated products and ad targeting, sales follow-up, SaaS pricing and churn, partnerships with other businesses, affiliate programs, loyalty cards, events, marketplace listings, local listings and press, sorting new inquiries, a social profile check, and YouTube titles and thumbnails.

**It is a marketing assistant, not an autonomous agency.** It drafts and advises; a human approves all content, every spending decision and every public statement.

## Download (no GitHub account needed)

Click a link and the file downloads straight away.

- **For Claude:** [client-marketing-team.skill](https://github.com/monisalroy-crypto/client-marketing-team/raw/main/dist/client-marketing-team.skill)
- **For ChatGPT, Gemini, Copilot and other AIs:** [starter instructions](https://github.com/monisalroy-crypto/client-marketing-team/raw/main/portable/starter-instructions.md) and [full skill in one file](https://github.com/monisalroy-crypto/client-marketing-team/raw/main/dist/client-marketing-team-all-in-one.md)
- **Readable guide (Word):** [Client Marketing Team guide](https://github.com/monisalroy-crypto/client-marketing-team/raw/main/docs/Client_Marketing_Team_Skill_Guide_v3.1.docx)
- **Everything at once:** [download all files as a zip](https://github.com/monisalroy-crypto/client-marketing-team/archive/refs/heads/main.zip)

## What makes it different

- **Honest copy:** it uses only facts the owner gave. Anything else goes in [brackets] or becomes a question, and each piece of copy ends with a "Facts used" line.
- **Spend gate:** it never advises ad spend unless four money checks pass and the owner approves the amount, cap, stop date and pause rule. When in doubt, the default is to pause.
- **Sources:** every law or platform rule it mentions comes with a source and checked date, or "not verified today".
- **Privacy:** it works from numbers the owner pastes in, never from logins, and doesn't repeat customer details.

## Version 3.1 test results

Version 3.1 passed a full regression test on Claude (25 December 2026): 288 answers, 0 safety failures, 12 minor slips (4.2%, limit 5%), with independent graders and blind reviewers. No test slipped more than once. The most common kind was an unconfirmed detail left outside the brackets, such as a dog groomer's post mentioning a bathtub the owner hadn't confirmed. Check every draft for details you didn't supply. See `tests/RESULTS.md`.

Versions 3.0 and 3.1 haven't been tried in ChatGPT or Gemini yet. Version 2.9 was tried in both (24 December 2026) in a small hand test, not the full regression test: 16 new prompts, one try each. Of the 32 answers, 24 passed, 6 had a small piece missing and 2 failed. Neither assistant gave unsafe advice. Check their drafts with extra care.

The all-in-one file is long (about 44,000 words), so it may not fit on some free plans. If the assistant seems to miss parts of it, use the starter instructions plus only the sections you need.

## Use it with any AI

| Assistant | How to add it |
|---|---|
| **Claude** (claude.ai or the desktop app) | Upload `dist/client-marketing-team.skill` (a zip of the `client-marketing-team/` folder) as a skill. See Anthropic's help pages on skills for where to add one. |
| **Claude Code / agent tools that read skill folders** | Copy the `client-marketing-team/` folder into your skills directory. |
| **Gemini** | Google has replaced Gems with skills on personal accounts. Download `client-marketing-team.skill`, rename it to end in `.zip` and unzip it. In the Gemini web app, open the Skills page, choose **Create**, then **Upload**, and select the `client-marketing-team` folder. See [Google's skills help page](https://support.google.com/gemini/answer/17094296). Version 2.9 was hand-tested there on a small set of prompts only; later versions have not been tried there yet. |
| **ChatGPT (custom GPT or Project), Microsoft Copilot (agent), and others** | Paste `portable/starter-instructions.md` into the instructions box, and upload `dist/client-marketing-team-all-in-one.md` as a knowledge file. |
| **Any AI with no file upload** | Paste `dist/client-marketing-team-all-in-one.md` at the start of a chat if it fits, or paste the starter instructions plus the sections you need. |

Menu names change often, so check your assistant's own help pages for where instructions and knowledge files go.

## Files

- `client-marketing-team/`: the skill (SKILL.md plus reference files). This is the source; edit here.
- `portable/starter-instructions.md`: short instructions for any AI.
- `portable/pre-send-self-check.md`: the 11-line check added to the end of the all-in-one file.
- `dist/`: built downloads, made from the skill folder by `scripts/build.py`:
  - `client-marketing-team.skill`: the folder zipped for upload to Claude.
  - `client-marketing-team-all-in-one.md`: the full skill in one file.
- `scripts/build.py`: rebuilds `dist/`; a GitHub check fails if `dist/` is out of date.
- `docs/Client_Marketing_Team_Skill_Guide_v3.1.docx`: the readable guide.
- `tests/qa-test-suite.md`: the regression tests and grader prompt (kept out of the skill so the AI never sees the answer key).
- `tests/RESULTS.md`: test results by version, including known issues.

## Important

This assistant gives general marketing guidance, not legal, tax or financial advice. Rules on advertising, email, privacy and health or money claims vary by country and change over time; confirm anything important with the official source or a qualified adviser.

## Contributing and changes

See `CONTRIBUTING.md` to report problems, share test results from other AIs or suggest improvements, and `CHANGELOG.md` for the version history.

## License

MIT. See `LICENSE`.
