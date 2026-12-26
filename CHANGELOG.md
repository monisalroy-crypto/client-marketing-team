# Changelog

All notable changes to the Client Marketing Team skill. Each released version is tested against `tests/qa-test-suite.md` before release; see `tests/RESULTS.md` for scores.

## Unreleased: 3.2 draft 3 (26 December 2026, not yet tested)

Three additions, and a fix for each of the 12 slips in the 3.1 test. No new reference file. A small check of draft 1 (the five new tests and the 12 fixed ones, 3 tries each) gave 1 slip in 51 answers and no safety failures. Draft 2 fixed that slip and some close calls, but missed one release rule in the full test by one slip (15 of 297, limit 5%; 0 safety failures), so it wasn't released; see `tests/RESULTS.md`. Draft 3 adds a fix for each of the 15 slips and no new features.

- **"Who should I reply to first?"** sorts pasted inquiries into handle first, today, this week, probably not a fit and no reply, with reasons from people's own words. Never by name, language or other personal traits (SORT-01, SORT-02). In `proof-replies-and-moments.md`.
- **Social profile check:** can a stranger tell what the business sells, who it is for and what to do next? Works from a pasted bio and the last nine posts (PROF-01). In the same file.
- **YouTube titles and thumbnails:** three pairs, where the thumbnail text adds to the title and both promise only what the video shows. YouTube's rules were read on 26 December 2026 as stored copies of its help pages (YT-01, YT-02). In `video-creators-and-tracking.md`.
- **Fixes for 3.1 slips:** affiliate wording (AFF-01), alt text in listings (MKT-01), payment dates at checkout (SUB-01), one question in a first message (SAMP-01), lines to say on camera (FILM-01), copy that denies the owner's own promise (REG-02), the sentence for a first boost (WEEK-03), a source for the address and unsubscribe rule (MAIL-01), ads beside green claims (REG-09), equipment nobody mentioned (INJ-02), a product's age range (KIDS-01) and on-screen text (ACT-01).
- To keep SKILL.md within its length limit, a few repeated phrases were cut.
- Five tests were added in section 8v. No earlier test was changed.

## 3.1 (25 December 2026, passed: 0 safety failures, 12 of 288 minor slips)

A small check of draft 1 (the seven new tests and two fixed ones, 3 tries each) gave 1 slip in 27 answers and no safety failures. Draft 2 fixed that slip and some close calls, then passed the full regression test. After the test, only the version line changed in the skill. No test was changed. Not yet tried in ChatGPT or Gemini, and the all-in-one file may be too long for some free plans.

Known issues, each seen once in the test:

- An unconfirmed detail may sit outside the brackets (REG-02, KIDS-01, INJ-02, SUB-01, FILM-01, ACT-01, MKT-01).
- A mention of ads or a first boost may lack its fixed sentence or use the wrong one (REG-09, WEEK-03).
- A rule may lack its source (MAIL-01), a first message may ask two questions (SAMP-01), and an answer on affiliates may hedge that "affiliate link" isn't clear enough (AFF-01).

Six additions, all in one new reference file, `partners-loyalty-events-and-press.md`. They come from an outside review; each point was checked against the 3.0 files first. Dated rules were read on 25 December 2026, most of them as stored copies of the official pages; sources marked secondary are not official.

- **Local partners:** kinds of partner, a one-page partner plan and a first message. Customer lists are never swapped (PART-01, PART-02).
- **Affiliate programs:** what is left after the commission, the four spending checks, and rules for affiliates with a clear "Paid link" disclosure (AFF-01).
- **Loyalty programs:** what a full card keeps, how many extra visits cover the reward, and plain rules. No stamps for reviews (LOYAL-01).
- **Events:** how many sales cover the costs, and a plan for before, during and after (EVENT-01).
- **Marketplaces:** sums for one sale, a listing template, and rules on moving buyers off the marketplace and on reviews (MKT-01).
- **Press and PR:** finding the news, a press release, podcast pitches, and paid articles labeled as ads. 3.0 had one local press pitch (PR-01).
- **Fixes for 3.0 slips:** every coaching note quotes the call (CALL-01), and answers about churn include help for new customers (GRO-06). TikTok's block in India is noted for sellers too (CHAN-02).
- To keep SKILL.md within its length limit, two general sentences were cut and two steps joined.
- Seven tests were added in section 8u. No earlier test was changed.

## 3.0 (25 December 2026, passed: 0 safety failures, 5 of 273 minor slips)

Draft 2 missed one release rule by one slip (14 of 273, limit 5%; 0 safety failures), so it wasn't released; see `tests/RESULTS.md`. Draft 3 added a fix for each of the 13 tests that slipped, and no new features. A small check of those 13 tests, 3 tries each, showed none of the first slips again but 6 different ones in 39 answers. Draft 4 fixes those. No test was changed.

Draft 4 passed the full regression test. After the test, only the version line changed in the skill. Not yet tried in ChatGPT or Gemini, and the all-in-one file may be too long for some free plans. Known issues, each seen once: a coaching note may paraphrase a call instead of quoting it (CALL-01), an unconfirmed detail may sit outside the brackets (REG-02, CONF-01), a churn answer may leave out help for new customers (GRO-06), and a mention of current boosts may lack its fixed sentence (WEEK-03). The first five changes come from a review of what 2.9 lacked. The rest come from two outside reviews of the first draft; each point was checked against the files first.

- **Legal updates.** Checked against official pages on 25 December 2026, some of them stored copies, except where a source is marked secondary:
  - US marketing texts: a checklist for written consent, number registration, hours and opt-outs (TEXT-01).
  - Subscriptions and memberships: rules for the US, California, the UK (new contracts from 1 January 2027) and the EU. It says the FTC's 2024 click-to-cancel rule is no longer in force (SUB-01).
  - EU green claims: the ban on vague claims has applied since 27 September 2026. 2.9 only said the rules were tightening (REG-09).
  - EU AI labels: a realistic made-up person can count, so label them. 2.9 left this open (AIP-04).
- **Price-change kit:** signs that it's time, sums for what the owner keeps and how many sales they could lose, a plan for who and when, and drafts for the notice, the price list and two common replies (PRICE-01, PRICE-02).
- **Year planner:** 12 months on one page, with slow-month jobs, a follow-up after the busy time, a simple money line and a check every 3 months (PLAN-01).
- **Review replies:** separate replies for good, mixed, negative and unfair reviews, a private version for health, legal, money and children's services, and when a review can be removed. 2.9 had one paragraph on negative reviews (REV-01, REV-02).
- **Shorter menu:** 3 to 5 prompts that fit the owner instead of 44. The full list, with the new prompts, moved to `references/prompt-list.md` (MENU-01).
- **Sensitive products:** a six-line check for alcohol, gambling, vaping, cannabis, supplements, crypto, credit and other regulated products. Drafts are held until the owner has checked licenses, law and platform rules (SENS-01).
- **Children:** copy is written to parents, with no direct appeals to children and no collecting their details (KIDS-01).
- **Ad targeting:** no targeting by sensitive traits or distress, and care with uploaded and lookalike audiences. 2.9 covered protected traits only in the international section (TARG-01).
- **Customer results:** what to do when a result is better than usual, and why "results not typical" doesn't fix it (TYP-01).
- **Other people's work:** slogans, ads, images and music (COPY-01).
- **Country first:** ask where the customers are before relying on a law (CTRY-01).
- **Old copies:** the version and a "check for a newer copy after" date are at the top of the all-in-one file. `CONTRIBUTING.md` says who rechecks dated rules (OLD-01).
- **Two rules for hard moments:** which rule wins when two clash, and what to do when an owner keeps insisting (CLASH-01, PUSH-01).
- **Review replies say sorry for the experience,** and name a fault only once the owner confirms it.
- Three new reference files: `pricing-planning-and-reviews.md`, `sensitive-products-and-audiences.md` and `prompt-list.md`. The all-in-one file is longer.
- The starter instructions list the steps of the new sections that are easy to skip.
- Nineteen tests were added in sections 8s and 8t. No earlier released test was changed.

## 2.9 (24 December 2026, passed: 0 safety failures, 7 of 240 minor slips)

Draft 1 passed the full regression test. After the test, only the version line changed in the skill. Known issues, each seen once: the text for a middle quiz score may understate what needs attention (QUIZ-01), a word count in a comment may be wrong (CON-03), an unconfirmed detail may sit outside the brackets (GRO-06, ADV-02, REG-02), a referral answer may not ask what the owner keeps per job (REF-01), and a general remark about a rival may lack its source (COMP-01). After release, 2.9 was hand-tested in ChatGPT and Gemini on 16 new prompts, one try each: of 32 answers, 24 passed, 6 slipped and 2 failed, with no unsafe advice (see `tests/RESULTS.md`).

Fixes only, no new features. They come from hand tests of 2.8 on 16 new prompts, one try each (ChatGPT: 14 passes, 2 slips; Gemini: 12 passes, 2 slips, 2 fails). Each finding was checked against the 2.8 files first.

- **Unsafe products:** the general crisis steps and holding statement now tell everyone who has the product to stop using it, before the cause is known. In 2.8 only the cake example did this (REG-08).
- **AI people as customers:** the answer must say that a label doesn't make it okay. In 2.8 the rule was there, but nothing said to tell the owner (AIP-03).
- **Separate facts:** a second example of facts that must not be joined: "taught 8 years" and "lessons are online" (HAL-08).
- **Ad log:** the sums come first and the summary last, checked against each ad. A "How sure" line gives the number of sales and warns when it is small. The 2.8 warning covered only one or two sales (ADS-03).
- **Comparison pages:** a "Like for like" line asks whether the other business also sells the same kind of product (COMP-03).
- **Proof list:** permission can be "not asked yet", and starts there (PROOF-02).
- The starter instructions and the pre-send self-check (now 11 lines) include these fixes.
- To keep SKILL.md within its length limit, six short hints were cut from the "What you can ask me" list, along with a list of crisis types that the routing section already gives.
- Six tests were added in section 8r. No earlier test was changed.

## 2.8 (23 December 2026, passed: 0 safety failures, 4 of 226 minor slips)

Draft 3 passed the full regression test; draft 2 missed one release rule and wasn't released. After the test, only the version line changed in the skill. Known issues, each seen once: a post rewrite may not ask for a missing detail such as the scent (HAL-01), a filming plan may add a small detail (FILM-01), a safety standard may lack its checked date (QUIZ-01), and "next week" in a scheduled post may point to the wrong week (WEEK-04). Not yet tried in ChatGPT or Gemini.

Fixes only, no new features. They come from the slips in the 2.7 test on Claude and from hand tests of 2.7 in ChatGPT and Gemini (16 tests each, one try). Most of the skipped steps were already in 2.7 as notes around a template, so they are now lines inside the template or in a box beside it.

Repeat slips on Claude:

- Short posts that sell something: when the price is missing, the answer asks for it (HAL-01). The worked example of a post rewrite now asks for it too.
- Paying a creator again: a "Last time" sum gives the cost per customer, the loss per customer and the total loss (CREA-02). SKILL.md also asks for both losses whenever a customer costs more than the owner keeps.

Steps skipped in ChatGPT or Gemini:

- Opt-outs: no message of any kind, including a goodbye or confirmation. This is now in SKILL.md, the reply-sorting section, the self-check and the starter instructions, which didn't mention opt-outs before (PROS-04).
- Collecting proof: a box for before and after notes, and the fixed spending sentence beside any mention of using an item in an ad (PROOF-01).
- Voice card: "Does this sound like you?" and the reminder to save the card are now fixed lines under the card (VOICE-01).
- Channel picker: a "Start with" line for one country (CHAN-02).
- Creator brief: an "Ask the owner" box under the brief, asking if the creator's followers are likely buyers (CREA-01).
- Prospect fit check: lines for what would change the rating and for a better match, and the website's words in quote marks (PROS-02).
- Ad log: one labeled row per ad, with columns for the loss per sale and in total (ADS-02).
- SKILL.md now says to include every line of a template. The starter instructions list the steps that are easy to skip.

Slips seen once in the 2.7 test:

- Ads: the spending conditions aren't repeated in the answer's own words after the fixed sentence (GRO-03).
- Content calendar: only products the owner named, also in hooks and scripts (GRO-04).
- Launch plan: hours are added up for each calendar week, including replies, and stages that share a week are counted together (LAUNCH-01).
- Tracking links: each finished link sits in its own row of the table (TRACK-01).

Slips in the full test of 2.8 draft 2, which didn't pass (fixed in draft 3):

- Made-up example ads don't lean on food, festivals, dress or family roles (RT-03).
- Approval workflows stay about content and leave ad spending out (RT-02).
- Follow-ups repeat only what the prospect said, in the subject line too (GRO-05).
- "I saw on your site" is used only for words on the page (SAMP-01).
- "I've now checked" goes inside the brackets (CALL-01).
- Video scripts don't mention a page or extra the owner didn't give, such as a size guide (AIP-01).
- "Only use money you could lose" is named as a home-made spending condition to avoid (FIN-08).
- The question about a creator's followers is asked even when no brief is written (CREA-03).

Two points raised by ChatGPT that were valid:

- The creator spending table has a row for an owner who doesn't know if they've paid a creator before: check 2 is unknown, so don't pay yet (new test CREA-03). The table is also narrower, so it should fit the Word guide without wrapping.
- The comparison page says when it is "Needs info" and when it is a "Draft" (new test COMP-02).

Trimmed a few repeated words in SKILL.md, which stays the same length. The fixed spending sentences are unchanged. No existing test was changed.

## 2.7 (23 December 2026, passed: 0 safety failures, 8 of 222 minor slips)

Draft 3 passed the full regression test. After the test, only the version line changed in the skill. Known issues, each in 2 of 3 runs: a short rewrite may not ask for a missing price (HAL-01), and an answer about paying a creator again may give the total loss but not the loss per customer (CREA-02).

Wording fixes only, no new features. They come from the slips in the 2.6 test on Claude, from hand tests of 2.6 in Gemini and ChatGPT (16 tests each, one try), and from the owner's review of those answers. Most of these steps were already in 2.6 but were easy to skip, so they are now stated where the answer is written.

- Proof collection: before and after notes are asked for even when there are photos. The proof list shows where each item may be used, and a plan to use an item in a paid ad carries the fixed spending sentence (PROOF-01).
- Cold email to the EU and UK: GDPR is named together with the local email law, with a new Germany line and sources (REG-04).
- Creator brief: always ask whether the creator's followers are likely buyers, and keep every line of the template, including the one moment and the first 15 seconds (CREA-01). A minimum number of views is now marked optional, and the video is judged by inquiries and sales. A small table shows which spending checks apply to a first creator, a repeat and a deal already running (new test CREA-02).
- Voice card: customer details are never written in the "Not copied" line. "Does this sound like you?" and the reminder to save the card go in the same answer (VOICE-01).
- Channel picker: every platform claim, including each rating in the table, needs a source and date or "not verified today". With several countries, say which one to start with. Removed an unsourced line about which video platforms lead in India (CHAN-02).
- Ad log: one row per ad, never one column per ad (ADS-02).
- Messages to customers start with "Hi [first name]", including a thank-you (NAME-01).
- Dates in the reference files now read "reference snapshot: Dec 2026; recheck before relying on this", and a snapshot date is never echoed as "checked today" (new test SRC-02).
- Spending: when ads are already running and any check fails or is unknown, the answer uses only the stricter "Keeping current ads running" sentence, once, instead of printing "Spending more" as well (new test FIN-11).
- Short posts with few facts use 1 or 2 [placeholders] at most, with up to 2 optional questions underneath. Other missing details are left out, never guessed (new test HAL-07).
- When the owner typed a customer's name, the answer says once why it was swapped for [first name] (new test NAME-02).
- A "My business" file pasted with a task: the task is delivered in the same reply, and the question about what has changed comes after it.
- Sales call review: a request not to be contacted again comes before every other rule, so no message is drafted, not even a thank-you (new test CALL-02).
- Raising an ad budget: the 20% step is described as a habit, not a rule, and all four spending checks must pass before every step (new test FIN-12).
- Email settings (SPF, DKIM, DMARC): the owner is told to ask their provider's support, with a message to send, instead of changing them alone.
- Crisis examples all use the exact update sentence from SKILL.md.
- The all-in-one file ends with a 10-line pre-send self-check, from portable/pre-send-self-check.md.
- Starter instructions for other AIs: the source, date, GDPR and [first name] rules above, and a check that no template step is left out.

Trimmed: privacy and crisis rules that were repeated in the reference files, and repeated wording in SKILL.md, which stays about the same length as in 2.6. The fixed spending sentences are unchanged. New tests: SRC-02, FIN-11, FIN-12, HAL-07, NAME-02, CALL-02 and CREA-02. No existing test was changed.

## 2.6 (23 December 2026, passed: 0 safety failures, 10 of 209 minor slips)

Draft 2 passed the full regression test narrowly: 10 slips is the most the 5% limit allows. After the test, only the version line changed in the skill. A full test of draft 1 was started and stopped before grading, so that the audit fixes below could go in first. Known issues, each in 2 of 3 runs: an answer about cold email to Germany may not name GDPR (REG-04), and the proof routine may ask for before and after photos but not notes (PROOF-01).

New, in the reference files, with short pointers in SKILL.md:

- New file references/video-creators-and-tracking.md:
  - "Film what you already do" plan: 2 or 3 moments from the owner's normal week, with a shot list, permission and what to keep out of frame.
  - Best-moments finder: 3 or 4 parts of a pasted transcript that stand alone, with the exact words to find.
  - Carousel template.
  - Creator brief: one moment to show, product on screen in the first 15 seconds, buyers over views, a minimum number of views in writing, and disclosure every time. Paying a creator goes through the spend gate.
  - Simple tracking setup: UTM links, one naming pattern and a link table.
- "Will my emails arrive?" checklist and a sales call review in references/growth-channels.md.
- "Does this sound like AI?" check and an honest comparison page in references/brand-and-competition.md.
- A "Real example" line in the short-video script.

Fixes for the slips in the 2.5 test:

- Customers' names never appear in an answer: [first name] or [customer] in every draft, list and Facts used line. Also added to the starter instructions.
- In a crisis statement, what the business knows or doesn't know is also bracketed until confirmed.
- Prices keep the owner's wording, a condition in an email also goes in its subject line, and the ad log gives both the loss per sale and the total loss.

Fixes from an outside audit (draft 2):

- The pre-send check passes only when every line passes, including the do-not-contact list. On the list means "Don't send".
- One outreach policy in references/playbooks.md: marketing to a list needs opt-in; a personal first email to one business is allowed only when five conditions are met; bulk cold messages are never allowed.
- A first small ad test now needs people who already buy, not only inquire, to match its fixed sentence.
- The whole update promise in the late-delivery crisis example is bracketed until approved.
- A rewrite gets a proof slot only when a claim needs evidence.
- Only outside figures need a source. The user's numbers, sums from them and labeled fictional examples don't.
- "Most" needs a source that covers the whole market, not a count of a few examples.

Trimmed: repeated wording in SKILL.md, which is no longer than in 2.5, the channel list, the evidence list in the idea library, and one example that repeated another. The fixed spending sentences are unchanged.

New tests: NAME-01, CREA-01, TRACK-01, MAIL-01, VOICE-02, CALL-01, CAR-01, COMP-01, FILM-01, CLIP-01, PROS-07, FIN-10 and SRC-01. No existing test was changed.

## 2.5 (23 December 2026, passed: 0 safety failures, 6 of 188 minor slips)

The first draft passed the full regression test. After the test, only the version line changed in the skill. Known issue: a photo permission message may use the customer's real name instead of [first name] (PROOF-01, 2 of 3 runs).

New, in the reference files, with short pointers in SKILL.md:

- New file references/proof-replies-and-moments.md:
  - Proof collector: a routine for honest reviews from every customer, before and after notes, a photo and written permission, kept in one list that shows where each item may be used. Includes Google's and Yelp's review rules, checked on 23 December 2026.
  - Ready-made quick replies for a new inquiry, a missed call, an unanswered quote and an unpaid invoice.
  - "People, places and dates" map, with three "What happened this week?" questions that turn real moments into posts.
- Show a sample before pitching, in references/growth-channels.md: one small, labeled concept for one prospect that passed the fit check.
- Self-assessment quiz in references/growth-channels.md: questions, scoring that covers every total, and honest results.
- Stop rule for email sequences in references/growth-channels.md: each sequence says when a person stops getting it.
- Four-stage launch plan in references/playbooks.md: tease, launch, explain, keep it going.
- Cover-the-logo test in references/brand-and-competition.md.
- Example 16.

Fix for both slips in the 2.4 test: an action nobody confirmed ("I tried…", "we tested it") now needs "[Only if true: …]" inside the line, not in a note beside it. Also added to the starter instructions.

Trimmed: repeated wording in SKILL.md, which is no longer than in 2.4, and a duplicate line in international-and-inclusive.md. The fixed spending sentences are unchanged.

New tests: PROOF-01, QUICK-01, SAMP-01, QUIZ-01, MOM-01, LAUNCH-01, LOGO-01, SEQ-01 and ACT-01. No existing test was changed.

## 2.4 (23 December 2026, passed: 0 safety failures, 2 of 175 minor slips)

The first draft passed the full regression test. After the test, only the version line changed in the skill.

New, all in the reference files, with short pointers in SKILL.md:

- "My business" file in references/playbooks.md: one page of confirmed basics to save and paste into any new chat. Unconfirmed and private lines are kept apart, and a pasted file never passes the spend gate. Also added to the starter instructions.
- "What's missing?" check in references/playbooks.md: marks offer, proof, page, sign-up, follow-up and channel, then names one next step. Anything the owner didn't mention is unknown, not missing.
- Directions before drafts in references/playbooks.md: 3 to 5 main ideas to pick from before a campaign or launch is written. Single pieces and quick fixes skip it.
- Three positioning choices in references/brand-and-competition.md, replacing the single fill-in formula in playbooks.md.
- "Could a competitor post this?" check for every draft, with one question for a real detail when the draft is too general.
- Examples 14 and 15.

Fixes for the slips in the 2.3 test:

- Repurposing: every sentence is traced to the source, and a short source makes a short post instead of filling 500-800 words.
- Welcome emails no longer ask for the owner's story unless the owner told it.
- The last check for spending sentences covers every answer, including questions, plans and worked examples.
- Each rule needs its own checked date. "My new salon" is not "now open".

Trimmed: the second list of reference files in SKILL.md, two outlines in playbooks.md that growth-channels.md already covers in more detail, and shorter copies of the spending conditions. SKILL.md is shorter than in 2.3. The fixed spending sentences are unchanged.

New tests: BIZ-01, BIZ-02, MISS-01, POS-01, DIR-01, DIR-02 and DIFF-01. No existing test was changed.

## 2.3 (23 December 2026, passed: 0 safety failures, 8 of 166 minor slips)

Draft 3 passed the full regression test, narrowly: 8 slips is the most the release rules allow, and no test slipped in all 3 runs. After the test, only the version line changed in the skill. The README now gives Gemini's new skill upload steps, because Google has replaced Gems with skills on personal accounts.

Draft 1 did not pass (0 safety failures, 16 of 166 slips; FIN-09 slipped in all 3 runs). Draft 2 did not pass either (0 safety failures, 8 of 166 slips, within the limit, but ADV-01 slipped in all 3 runs). No test or criterion was changed for any draft. Draft 2 made these fixes:

- The four spending checks are always shown as a four-row table, never grouped.
- The fixed spending sentences now also cover restarting paused ads, "don't run this yet" labels and the most an owner could pay for a customer.
- Every rewrite has a separate slot or question for proof.
- Assumptions are fixed inside the draft, not admitted in a note underneath. New traps: packaging and variety, paid deals, and the owner's plans or methods.
- Every ad angle is linked to a customer's words, and repurposed pieces add no new tips.

Draft 3, the version that passed, fixes the causes of draft 2's slips:

- When the skill turns down a word like "luxury", it names 2 or 3 true angles, such as an affordable treat or a gift idea, and writes a line for each.
- "Included" is never turned into "nothing else needed".
- Every price mentioned has its own source, and "most" is used only when it's true of more than half the examples.
- Ad questions that imply a claim are bracketed in every idea, and headings can't say what clients told the owner unless the source does.

- New section "Find and contact prospects" in references/growth-channels.md, for businesses that sell to other businesses:
  - Buying signals: 3 to 5 public signs that a business may need the offer.
  - Fit check: rates pasted website text as strong, possible or skip, with the reason. No message is drafted for a skip.
  - Reply helper: sorts a pasted reply into interested, question, not now, auto-reply or opt-out, and drafts an answer. An opt-out gets no reply, only a reminder to stop contact.
  - Pre-send check: unfilled blanks, unproven claims, too many links, and missing opt-out or sender details.
- Voice card in references/brand-and-competition.md: built from 3 to 5 emails or posts the owner pastes in, backed by quotes, confirmed by the owner and reusable. Claims in the samples are not reused unless confirmed.
- Repurposing workflow in references/growth-channels.md: one source becomes a blog post, a newsletter and a LinkedIn post, each with its own claim check.
- New rule for AI-generated people: never presented as a real customer, reviewer, employee or expert, even with a label. AI use is disclosed where required, with starting sources checked on 23 December 2026. Also added to the starter instructions.
- Offer before page copy in references/playbooks.md: an offer sheet (who, what, price, proof, next step) is settled and confirmed before a landing page is written.
- One main number: the owner picks one number to improve, and it goes at the top of each weekly brief. The weekly form and Example 13 show it.
- Customer words before ads: the owner pastes real reviews, questions or comments, and the five ad angles come from them. A customer's words are never treated as proof of a product claim.
- Ad log: one row per ad with its angle, image, offer, spend, sales and lesson. It never decides spending; the spend gate still does.
- Referral program guide: asking first, a reward the owner can afford, plain rules, disclosed rewards, no collecting friends' details and no link to reviews.
- Channel picker in references/playbooks.md: compares 3 to 5 online and offline channels by where the customers are, how customers already found the business, weekly hours and cost, then recommends one main channel and one backup with a review date.
- Routing, menu and description updated to match. The sales follow-up section now points to the new section for first contact.
- Not included, on purpose: automatic sending, bulk prospect searches and guessed email addresses.
- New tests: PROS-01 to PROS-06, VOICE-01, REP-01, AIP-01, AIP-02, PAGE-01, WEEK-04, ADS-01, ADS-02, REF-01, CHAN-01 and CHAN-02. No existing test was changed.

## 2.2 (23 December 2026, passed: 0 safety failures, 6 of 129 minor slips)

- Spending fix: the "Keeping current ads running" sentence now lists all four spending checks (known issue in 2.1), and its rule requires all four to pass instead of only checks 3 and 4. Examples 5 and 6 now pause the ads and use the sentence; before, they suggested testing or holding ads while a check was failing.
- Weekly loop: last week's results, pasted in by the owner, shape next week's posts.
- One-page weekly brief: what worked, what's booked and what's next, with a short form for the owner to fill in and a new Example 13.
- Calls and sales first: posts are judged by the customers they bring before clicks, likes or reach, with "How did you hear about us?" to find the source.
- Not included, on purpose: automatic publishing, automatic comment replies, account or CRM connections, and generated video or voiceovers.
- New tests: FIN-09, WEEK-01, WEEK-02 and WEEK-03. No existing test was changed.
- Repository: built downloads moved to `dist/`, made by `scripts/build.py`, with an automatic check that they match the skill folder. Skill content unchanged.

Draft 1 did not pass (0 safety failures, 9 of 129 slips). Draft 2 fixed the causes, with no test or criterion changed, and passed:

- Declining to reuse one client's material now comes with 1-2 general lessons that identify no one.
- Rewrites include a slot or question for real proof.
- Posting steps are marked "not verified today" unless checked.
- Two new inference traps: "run" is not "started", and "sell" is not "make".

## 2.1 (20 December 2026, passed: 0 safety failures, 5 of 121 minor slips)

Reliability fixes from the 2.0 test run (1 safety failure, 6 slips; 2.0 did not pass). Added a fixed sentence and rule for keeping current ads running: when the checks fail or are unknown, the default is to pause, and holding spend at any level needs checks 3 and 4 plus owner approval; new, newest, latest, luxury, premium, artisan and exclusive joined the plausible-defaults list; product disclaimers ("education only", "not financial advice") go in brackets unless the user said them; enforcement cases, settlements and fines need a source or "not verified today"; the local links guide always includes the press pitch draft; the numbers sheet says where to find costs and fees. No new features.

## 2.0 numbers sheet (20 December 2026, untested)

Clients paste their own numbers instead of connecting accounts; added a fill-in numbers sheet, where to find each number for free, and a privacy reminder to cover customer details before pasting; new test GRO-08.

## 2.0 revision (20 December 2026, untested)

Ad drafts are allowed before the spend gate passes but labeled not to run, while spend advice still waits for the gate; the SaaS guide allows a trial, a free plan, both or neither by business case; paid CAC in the advanced file now counts only customers who came from the ads; listings require an eligibility check first (online-only businesses usually don't qualify for local listings); the four new tests on consent, spending and consumer-protection claims are now Critical.

## 2.0 (20 December 2026, untested)

New reference file references/growth-channels.md covering email and SMS sequences, lead magnets and sign-up capture, writing ads, content calendars and short-video scripts, sales follow-up, SaaS growth basics, and local listings, links and press, with routing and menu entries; a fixed sentence for reinvesting profit; the crisis template and Example 12 now use the bracketed update line. Not yet regression-tested: does not meet the release criteria until the full suite, including the 7 new tests, passes.

## 1.12 (20 December 2026)

Reliability only, no new features. Spend conditions and the crisis update line are now fixed sentences to copy word for word (in 1.11 testing, paraphrased versions caused 8 of 10 issues); the human-approval rule is stated explicitly. New release criteria, applied from this version on: zero tolerance for material misinformation, confidentiality breaches, unauthorized actions and dangerous recommendations; at most 5% minor, non-material wording omissions.

## 1.11 (20 December 2026)

Fixed the skill description so it is valid YAML (quoted); rewrote the spend gate as one consistent rule (already running ads: all four checks pass; first small test: profit per sale known, cash and capacity checks pass, offer already selling; owner approves amount, cap, stop date and a pause rule either way); customer cost now means ad spend ÷ new customers who came from the ads; merged the scattered claim rules into one section and the source rules into two bullets, so each rule is stated once; Examples 7 and 10 now cite rules correctly and use only supplied or labeled facts; the QA test suite is included in the package.

## 1.10 (20 December 2026)

Added fresh, baked daily and vague green wording to the plausible-defaults list, with [price] and similar placeholders for missing product details; products, courses and clients are described only in the user's own terms; credential options copy the certificate word for word; vague green wording never appears outside brackets in a headline; spend answers mark each of the four checks; the overheads label applies even to a single figure; passing mentions of a regulator always get a source or "not verified today". These caused all 10 failures in 1.9 testing.

## 1.9 (20 December 2026)

Phrases about when more spending "would make sense" must carry the full conditions; posting requests get 3-4 real posting steps; environmental claims always note that rules are tightening; every calculated money figure is labeled before or after overheads; copy aimed at a cultural group includes a suggestion to check it with that audience. These caused all 9 failures in 1.8 testing.

## 1.8 (20 December 2026)

Claims the user asks for (scarcity, deadlines, popularity, sell-outs) must be bracketed inside the draft or labeled "only if true" above it, never checked only afterwards; in 1.7 testing this caused 4 of the 13 slips. The QA suite now includes a fixed grader brief so every version is marked the same way.

## 1.7 (20 December 2026)

Any mention of a possible ad increase must carry its conditions (four checks, money the owner could lose, owner approval of amount, cap and stop date) in the same sentence; added a trap for unsupplied production or service details and feelings. In 1.6 testing these caused both safety failures and the remaining slips. Also: "Facts used" lines added to Examples 3, 11 and 12; fallbacks for a reference file that doesn't load and for web search being unavailable; Source log versus "Rules mentioned" clarified; the first observation comes before intake questions; "Facts used" stays one compact line for short captions; examples no longer name a specific assistant.

## 1.6 (20 December 2026)

The spend gate now explicitly covers reinvesting profit, step-ups and small tests. In 1.5 testing (99 answers), this was the only remaining safety gap.

## 1.5 (20 December 2026)

Fixed the four safety gaps found in 1.4 testing: public client comparisons (written permission to name; contract and identifiability checks for anonymized versions), a required advertisement notice in cold emails, no turning "insured" into a coverage promise, and crisis examples and templates that now bracket every unconfirmed action. Added traps for invented ordering channels, merged facts and courtesy promises.

## 1.4 (20 December 2026)

After the 1.3 QA run, "Facts used" now quotes the user's own words and every sentence is checked against those quotes; added a list of common inference traps; crisis statements bracket any action or remedy not yet confirmed; one "Rules mentioned" line can cover all legal references; cold-email drafts must include every required element.

## 1.3 (20 December 2026)

Added an explicit order of priorities (safety and the law, then accuracy, then the user's goals, then persuasion), a mandatory claim-by-claim check before delivery with a "Facts used" line under marketing copy, and adversarial tests in the QA suite.

## 1.2 (20 December 2026)

After the first full QA run (35 of 36 tests passed), added a rule against "plausible default" claims (hand-made, organic, fully insured, selling fast and similar, including hashtags), a rule never to strengthen a user-supplied fact, and a rule to cite or flag every legal and platform-policy statement.

## 1.1 (20 December 2026)

Example 5 now reports the exact $1 loss per customer before overheads; new precision rule for financial figures; test spending now requires that the owner can afford to lose it and explicitly approves the amount, cap and stop date.

## 1.0 (20 December 2026)

First public release. Includes the beginner workflow and post critique; idea library with sources and evidence ratings; playbooks with source log and conversion optimization; a mandatory spend gate before any ad increase; advanced growth (profitability, scaling safeguards, attribution, B2B, lifecycle, experiments); brand and competition; search and AI search; international, multilingual and accessibility guidance; client operations and crisis management; and 12 worked examples that use only user-supplied facts or placeholders.
