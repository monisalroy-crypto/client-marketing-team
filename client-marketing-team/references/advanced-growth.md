# Advanced growth

Use this file when the business has real sales data, spends on ads, sells to larger organizations, or the user asks for depth. Explain every term in plain words with a real example, and label every estimate and assumption. Never invent numbers; if data is missing, say what to track first.

## 1. Unit economics: is each customer profitable?

- **Net revenue per order:** price − discounts − refunds and chargebacks − payment fees (exclude sales taxes collected).
- **Contribution per order:** net revenue − variable costs (product or materials, delivery, shipping, fulfillment, per-order support). Example: $80 net revenue − $35 variable costs = $45 contribution.
- **Contribution per customer:** the total contribution from a customer over a stated time horizon (first order only, 90 days or 12 months). Always state the horizon.
- **Break-even customer acquisition cost (break-even CAC):** the most you can pay to win a customer without losing money over that horizon, which equals the contribution per customer. Example: with $45 contribution on the first order and no repeat purchases counted, break-even CAC is $45.
- **Target CAC:** set it below break-even, with a safety margin for errors, refunds and overheads. The margin is a business decision for the owner; label any suggested figure as an assumption.
- **Paid CAC vs fully loaded CAC:** paid CAC = ad spend ÷ new customers who came from those ads (tracked with links, codes or "How did you hear about us?"). If you can't separate ad customers from others, say so: dividing by all new customers makes paid CAC look lower than it is. Fully loaded CAC also includes the other sales and marketing costs (tools, agency fees, staff time). Report both, and say which is which.
- **Payback period:** CAC ÷ monthly contribution per customer. Example: $90 CAC ÷ $30 per month = 3 months. Compare the payback period with the cash the business has available.
- **Lifetime value (LTV):** use contribution, not revenue, from real customer groups over a stated horizon. Be conservative and never extrapolate from very new groups.

## 2. Cohort profitability

A cohort is a group of customers who first bought in the same period (for example, the same month), ideally split by acquisition channel.

1. For each cohort, track: number of customers, CAC, retention, repeat orders and cumulative contribution per customer at 30, 60, 90, 180 and 365 days.
2. A cohort is profitable on acquisition when its cumulative contribution per customer exceeds its CAC. Note the day this happens (the payback point).
3. Compare cohorts with the same age only, and flag cohorts too young to judge.
4. Look for trends: are newer cohorts paying back slower? Which channels bring customers who stay and buy again?

```
COHORT TABLE
Cohort | Channel | Customers | CAC | Retention 90d | Contribution/customer 30d | 90d | 180d | Payback day | Notes
(N/A where the data does not exist yet)
```

## 3. Safeguards for scaling ads

All recommendations are drafts. The user makes any budget or account change.

### Before scaling, all must be true

- All four spending checks in SKILL.md pass, and the owner has approved the exact amount, a cap, a stop date and a pause rule. Nothing below replaces them.
- Tracking has been checked end to end (test purchase or booking recorded correctly, no duplicates).
- The offer and landing page convert at the test budget.
- CAC at the test budget is below target CAC, measured over enough conversions to be meaningful (say how many there were).
- Refund and chargeback rates are known (they arrive late, so wait for them).
- The business can deliver more orders without hurting quality, and has the cash to wait for payback.

### While scaling

- **Increase budgets gradually, and only while all four spending checks still pass.** Go through them again before every step. If one fails or is unknown, don't raise the budget at all. Some advertisers use steps of about 20%, but that is a habit, not a rule: it can be too much for a thin margin, a small cash cushion or only a few sales. The right step is one the owner has approved and could afford to lose.
- **Watch marginal CAC, not just average CAC.** Marginal CAC is the cost of the extra customers that the extra spend brings. As spend rises, costs usually rise too.
- **Check the overall picture:** total revenue ÷ total marketing spend (sometimes called MER), alongside platform-reported results, which often over-count.
- **Test whether ads cause the sales** where possible (holdout or geographic tests), since some buyers would have purchased anyway.
- **Watch for creative fatigue** (rising frequency, falling click-through), and refresh creative.

### Stop-loss rules (agree them before scaling)

- Pause or step back if CAC stays above break-even over an agreed number of conversions or days.
- Pause if refunds, complaints or delivery problems rise.
- Keep hard daily and monthly spending caps, plus a cash-flow limit the owner sets.
- Pause if tracking breaks, and fix it before judging results.

## 3b. Attribution: which marketing gets the credit?

Attribution assigns credit for a sale to the marketing touchpoints a customer saw. Every model is a simplification: compare several, and treat incrementality tests as the strongest evidence. Plain-English rule for beginners: "Ask new customers how they found you, and track the source of each sale."

- **First-touch:** all credit goes to the first interaction. It shows what creates awareness, but ignores everything that closed the sale.
- **Last-touch (or last non-direct click):** all credit goes to the final interaction. It is simple and is the default in many tools, but it over-credits retargeting, branded search and email, and under-credits awareness.
- **Multi-touch, rule-based:** linear (equal credit to every touch), time-decay (more credit to recent touches) and position-based (for example 40% first, 40% last, 20% spread over the middle). These show the whole journey, but the weights are arbitrary.
- **Data-driven (algorithmic):** a tool such as Google Analytics 4 estimates credit from patterns in your data. It needs good volume, and it works as a black box. Tools change which models they offer (GA4 retired several rule-based models in 2023), so check current options.
- **Self-reported:** a required "How did you hear about us?" question at checkout or booking. It captures word of mouth, podcasts and offline channels that tracking misses, though people's memory is imperfect.
- **Incrementality (causal):** holdout tests (some people don't see the ads), geographic tests (ads on in some regions and off in others) and platform conversion-lift studies. These answer "would these sales have happened anyway?" and are the strongest evidence.
- **Marketing mix modeling (MMM):** statistical models of spend and sales over time. It needs a lot of history and is mostly for larger budgets; open-source tools exist, such as Meta's Robyn and Google's Meridian.
- **Blended check:** total revenue ÷ total marketing spend (MER), as a sanity check against any single model.

### How to use them

1. Start with consistent UTM tags (simple setup in video-creators-and-tracking.md), a tracked conversion event and the self-reported question.
2. Compare first-touch, last-touch and self-reported results side by side; disagreements show where credit is uncertain.
3. Before big budget decisions, run an incrementality test on the biggest channel.
4. Report attribution as a range with its limitations, never as exact truth. Respect consent rules for tracking (cookie banners, opt-outs).

## 4. Enterprise and B2B marketing

- **Buying committee:** map every role (economic buyer, champion, users, technical evaluator, procurement, legal and security) and what each one needs to say yes.
- **Ideal customer profile and account tiers:** define the best-fit organizations (industry, size, triggers, tech stack). Tier 1 gets 1:1 account-based marketing, Tier 2 gets 1:few, and Tier 3 gets 1:many.
- **Content by role and stage:** problem education, business case and ROI model (with labeled assumptions), comparison guides, security and compliance documents, implementation plan, and case studies (with permission).
- **Sales and marketing alignment:** agree written definitions for each lead stage (for example, marketing-qualified and sales-qualified), hand-off rules and follow-up times.
- **Pipeline metrics:** pipeline created, stage conversion rates, win rate, average deal size, sales-cycle length, and pipeline sources.
- **Long cycles:** plan multi-month nurture, executive briefings and procurement timelines. Never pressure, and never exaggerate references or integrations.
- **Outreach:** follow the outreach policy in playbooks.md, one account at a time. Drafts only.

## 5. Customer lifecycle management

Map each stage with a trigger, a message, a channel, an owner and a metric:

1. **Acquire:** first purchase or sign-up.
2. **Activate:** the first real value (first use, first result) as fast as possible.
3. **Engage:** helpful tips and check-ins based on behavior.
4. **Retain:** spot churn signals (falling usage, missed orders, complaints) and respond early.
5. **Expand:** relevant upgrades or add-ons, only where they truly help.
6. **Advocate:** ask all customers (not just happy ones) for honest reviews, with no incentive of any kind for reviews. Referral rewards are fine if disclosed, legal locally and never tied to leaving a review.
7. **Win back:** a respectful re-engagement offer that honors opt-outs.
Rules: segment by behavior and consent; cap how often each person hears from you; make cancellation as easy as sign-up; use satisfaction surveys (such as NPS or CSAT) to learn, not as proof of results; track retention, repeat rate, expansion revenue and churn reasons by cohort.

## 6. Rigorous experiments

1. **Write the plan before launch:** hypothesis, primary metric, guardrail metrics (cost, refunds, unsubscribes, lead quality), the smallest effect worth detecting, and the decision rule.
2. **Sample size:** estimate it with a power calculation (common conventions are 80% power at a 5% significance level). If the business can't reach that sample in a reasonable time, say so and use the low-traffic options below.
3. **Randomize properly:** choose the right unit (visitor, customer, account or region) and check that the groups end up the expected size. A mismatch means the test is broken.
4. **Run full cycles:** run whole weeks to cover day-of-week patterns, and watch for novelty effects.
5. **Don't peek and stop early,** unless you use a sequential method designed for that. Correct for multiple comparisons when testing many variants or metrics.
6. **Measure true impact** with holdout groups where possible (incrementality).
7. **Record every result,** including tests that showed no difference, with the uncertainty and the decision made.
Low-traffic options: customer interviews, before-and-after comparisons clearly labeled as observational, sequential small tests, and qualitative feedback. Never claim statistical significance that wasn't calculated.
