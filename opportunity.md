# Can a buyer discover what your product actually does?

Decision memo · 1 January 2027 · USD

**Run a four-week pilot as an independent open-source project. Defer the hosted platform.** Start with technical founders and developer relations teams whose users ask assistants how to accomplish a task. The paid hypothesis is that these teams will buy an occasional, credible check across consumer products after they ship something. Demand for that specific service is unproven.

Sources are public documentation, price sheets, repositories and a prior first-party discovery exercise. No paid accounts were tested. Product capabilities are vendor claims. The [Notra homepage](https://www.usenotra.com/) labels its example tables as sample data. They tell us nothing about customer lift or retention.

## What Notra actually sells

A team can delegate a substantial part of its marketing operations. The value is in how the parts work together.

| Stage | What a team gets | Implication |
|---|---|---|
| Start | [One free scan](https://www.usenotra.com/features/free-scan) per company with a qualifying work email, up to 15 questions across up to four engines. Confirm suggested competitors and questions. | A real baseline. The free allowance doesn't establish whether a fix worked. |
| Define demand | [Projects](https://www.usenotra.com/docs/geo/product-map), aliases, competitors, Search Console suggestions, prompt groups, multi-turn sequences and beta buyer personas. | Suggested prompts are hypotheses. Search queries provide clues, not a census of assistant conversations. |
| Observe | [Scheduled and manual scans](https://www.usenotra.com/docs/geo/how-scans-work) with per-project settings, stored answers and a separate judge. Daily through 30-day intervals. | Each engine, language and repeat can add cost. Keep cohorts fixed when comparing. |
| Diagnose | Mentions, recommendation, position, sentiment, competitive share, sources, third-party pages where rivals appear, and [reasons a brand lost](https://www.usenotra.com/docs/geo/metrics/recommendation-rate), including factual mistakes. | Even an accurate mention may fail to help a buyer. Some diagnostics are exposed through API and MCP ahead of the UI. |
| Act | [Autopilot](https://www.usenotra.com/features/autopilot) proposes new content, edits and technical fixes as draft PRs. Slack review, optional automatic merging, hosted sites, writing and distribution are part of the wider offer. | A draft PR alone is already available elsewhere. Teams may prefer a narrowly scoped edit to one existing guide. |
| Follow up | [Alerts](https://www.usenotra.com/docs/geo/alerts), citation changes, [agent traffic](https://www.usenotra.com/features/ai-crawler-logs), web analytics, Google and Bing search data, and post-level citation tracking. | Distinguish a fetch, visible citation, referral, signup and activated account. A scan alone measures none of the last three. |

**Collection matters.** [Notra describes](https://www.usenotra.com/) app results for ChatGPT, Gemini, Copilot, Google AI Mode and AI Overviews. Claude and Perplexity use web-enabled APIs. Grok, Kimi, GLM and DeepSeek are described as answering from training. Do not average the three routes into a claim about real audience reach. Locale, account context and model changes add variation even within a route.

### How far the agent can go

The [public MCP catalog](https://www.usenotra.com/mcp) is unusually extensive. An agent can configure projects, import questions, run a single prompt again, inspect searches and cited URLs, fetch original answers, and export records incrementally. It can reserve a gap for its own writer, avoid duplicate work with Autopilot and open a draft PR. The [December releases](https://www.usenotra.com/changelog) show investment in search data and project-specific automation.

Three details change the competitive assessment.

- The catalog's `export_geo_checks` can include answer text. Portability alone is a weak pitch. The distinction is who can run the next scan if the subscription ends. Notra [owns the scan credentials and billing](https://www.usenotra.com/docs/geo/how-scans-work).
- The mention alerts [repeat selected buying prompts three times](https://www.usenotra.com/docs/geo/alerts) and charge for extra answers. Some change events wait for confirmation.
- The MCP tool `get_geo_content_citations` compares a targeted prompt with other prompts over 14 days on each side of publication, subject to citation, linkage and sample requirements. A general before-and-after report would duplicate real functionality. That comparison cannot isolate causality by itself.

### Economics of the bundle

[Notra list prices](https://www.usenotra.com/pricing). One answer is one prompt answered by one model in one scan. Annual brand prices equal ten monthly payments.

| Monthly plan | Price | Answers | Projects | Long posts | Analytics events |
|---|---:|---:|---:|---:|---:|
| Free | $0 | One qualifying scan | — | — | 1M/month |
| Starter | $100 | 6,000 | 1 | 10 | 5M |
| Growth | $250 | 16,000 | 3 | 25 | 15M |
| Scale | $550 | 35,000 | 10 | 50 | 30M |

Agency tiers at $199, $399 and $799 pool 10k, 20k and 40k answers across 15, 40 and 100 client projects. White-label access and extra prospect slots change the economics for agencies. Enterprise is custom. Avoid selling to agencies first unless the pilot uncovers repeated demand for client reporting.

At full Starter usage, allocating the entire fee to answers gives 1.67 cents each. A founder testing ten questions on two surfaces three times before and after one release uses 120 answers, or 2% of that allowance. In one billing month that is 83 cents per used answer. With 100 questions, two surfaces and one daily observation for 30 days, Starter is fully utilized. **The advantage is paying for a small job when it matters.** A heavy user who also wants analytics and writing may prefer the bundle.

## Competitive reality

| Alternative | Evidence | What survives as an opportunity |
|---|---|---|
| [PromptBeacon](https://yotambraun.github.io/promptbeacon/) · [source](https://github.com/yotambraun/promptbeacon) | Apache-2.0, local history, BYOK, grounded and ungrounded runs, confidence intervals, CLI, MCP, pytest, Actions, protocols and CI thresholds. Directly targets libraries and developer products. | Test its output as an input before building adapters. Compete on a better product decision than a visibility score. |
| [Self-hosted AI Visibility Tracker](https://github.com/Open-Source-SEO-Tools/ai-visibility-tracker) | AGPL, user keys, mentions and citations. | A self-hosted dashboard is already an option. |
| [Vantage](https://vantagemcp.dev/) | Three-question public check, 30 free checks monthly inside agents. | No-login acquisition and an agent-first experience already exist. |
| [Cite42](https://www.cite42.dev/pricing) | REST and MCP, $1 trial, $25 non-expiring top-up. Visibility costs 1–6 cents per model at top-up rates. | A particularly direct substitute for occasional agent-driven research. Check the exact tool and model before comparing costs. |
| [Surfaceable](https://www.surfaceable.io/pricing) | Free monthly five-question scan across seven engines, $19 monthly brand plan and non-expiring prepaid credits. | Recurring free measurement is already available. |
| [Profound FactCheck](https://docs.profound.com/answer-engine-insights/factcheck/about) | Checks claims against a knowledge base and identifies associated citations. | Accuracy on its own is occupied. Test for omitted capabilities even when the answer never names the company. |
| [Promptfoo](https://www.promptfoo.dev/docs/configuration/expected-outputs/) plus a collector and a coding agent | Custom assertions, rubrics and grouped evaluations. | The DIY alternative sets the bar. Save setup and review time with a useful method and reliable collection. |

[Practitioner discussion](https://www.reddit.com/r/SEO_for_AI/comments/1yky6ma/ai_visibility_tools_arent_worth_it_for_most/) shows both frustration with pricing and willingness to build in-house. These anecdotes are self-selected. They also suggest low switching costs. Public offers establish supply, not willingness to pay, market size or retention.

## First product

**“Give me one question customers ask, the page that should answer it, and a case where your product would be the wrong choice.”** The output is a short evidence-backed decision a maintainer can accept, dispute or defer in their editor.

Consider a hosted CI product. A developer wants to keep a workflow running after an included allowance runs out. The assistant suggests using multiple services. That may be helpful, yet it leaves the developer to coordinate them manually. The distinctive capability is automatic switching at configured limits. A separate billing question should send the developer to the account owner. Pitching a runner there is a failure. A claim that switching guarantees zero charges is also a failure.

| Observation | Interpretation | Suggested action |
|---|---|---|
| No answer explains switching, regardless of brand | The method itself may be hard to discover, or the question is too broad. | Review a second natural phrasing. Inspect retrieved sources before proposing an edit. |
| The answer explains switching and picks a competitor | The category is understood. | Inspect the cited comparison and whether the product actually qualifies. |
| The answer picks the product but invents a guarantee | Potentially harmful recommendation. | Check the cited passage against versioned product evidence. Flag it for review. |
| The answer correctly refers a billing issue to the account owner | Correct exclusion. | Preserve it as a control. Never optimize this question for mentions. |
| Answers vary widely, or the evidence is incomplete | No reliable change demonstrated. | Keep the raw counts and withhold a win claim. |

### What belongs in the repository

1. A small versioned file with buyer tasks, exclusions, approved facts, caveats, evidence URLs, locale and a spend limit. Keep private prompts, analytics and transcripts out of public examples.
2. Local import of an existing answer or saved run, plus one BYOK collector. Try PromptBeacon JSON first. Verify it preserves full answers, prompt identity, citations, route and failure status. Use another adapter only for missing evidence.
3. One local engine exposed through CLI and MCP. Let the agent estimate, run, inspect, compare and draft a handoff. Return Markdown for people and JSON for automation. The user's editor can write the patch. Keep remote writes optional.
4. A record tying each approved change to a live URL, verified publication time and follow-up. Generate a small issue or calendar reminder locally. Offer hosted collection only when requested.

The brand and expected answer stay out of blind questions. Record unaided, after asking for alternatives, and after naming the product separately. Start every independent trial in a fresh session. Give grading context only to a separate reviewer. Store excerpts and allow corrections. Treat page text and model output as untrusted data. BYOK keeps credentials under the user's control, but prompts still go to the selected provider.

### What to measure

Report raw counts by task and surface for method described, brand named, appropriate recommendation, supported claims, owned citation and inappropriate recommendation on controls. Show failures separately. A missing answer is not a negative. Freeze the prompt set, product reference, region, search settings, collection route and rubric. Flag model or route changes. Use matched unrelated questions to watch for broad movement as well as negative controls to detect bad recommendations.

[Repeated observations](https://arxiv.org/abs/2604.07585) matter. In [one 60,000-response study](https://arxiv.org/abs/2611.30819), first items differed 32% of the time across repeat answers. That figure is study-specific. Three trials expose instability but cannot resolve small effects. Recheck a week after confirmed publication, then later if indexing is unclear. Keep referrals and activation in a separate 28-day review when available. Do not gate a release on fluctuations or claim that an edit caused a change.

## Paid paths to test

**Free indefinitely.** Local runs, history, schedules through the user's CI, all scoring, MCP, exports, unlimited projects and manual imports. A user can complete a real baseline and retest without signing up. Publish a permissively licensed core and synthetic examples. Keep customer files separate.

**First sale.** Offer a $9 prepaid check with a follow-up included. Ten questions including controls × two named surfaces × three repeats × two windows = 120 answers. Quote the actual surfaces and method before purchase. Send a portable report to the agent or by download. No automatic renewal. A manual pilot tests willingness to buy the report. A self-service reorder tests whether the software has value without consulting.

**Later.** Test $12/month for hands-off scheduling across projects, private team history and notifications with BYOK. Offer prepaid collection separately. Skip unlimited bundled usage. Add a consultant pack only after repeated multi-client use.

### What a run might cost

- [Cloro](https://cloro.com/pricing/) lists 500 recurring base credits plus rewards up to 3,000. ChatGPT web costs five credits and Gemini four. The example above uses 60 of each, or 540 credits. Eight questions fit the base allowance at 432. Lite costs $30 for 37,500 credits. At full utilization the 540 credits allocate $0.432 to a check. A single customer cannot buy that fraction directly. Confirm commercial redistribution rights, retention, region support, capture quality and uptime before reselling.
- [Claude web search](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool) costs $10 per thousand searches plus [tokens](https://platform.claude.com/docs/en/about-claude/pricing). A different experiment using 120 Claude API answers with one search each would spend $1.20 on search alone. Multi-search and context can dominate. This is not a Claude app observation.
- At $9 and a proposed 70% gross margin, direct costs must fit $2.70 per order. With a dedicated $30 plan and no other costs that takes at least 12 orders per month. At 20 orders, $1.50 each goes to that plan, leaving $1.20 for grading, retries, payments, delivery and support. Human analysis will overwhelm this budget. Measure it separately. Limit calls, retries and output up front. Reject an over-budget run before it starts.

At $9 per check, $3,000 monthly revenue takes 334 orders a month before expenses. At $12 recurring it takes 250 subscribers. These are scale requirements, not forecasts. Occasional founders may be an excellent open-source audience and a weak recurring business. Teams with frequent releases and consultants reusing the workflow are the next segment to test.

## Four weeks to decide

| When | Work | Evidence to keep |
|---|---|---|
| Week 1 | Replay an existing case locally. Compare a PromptBeacon report plus an agent against the proposed method on identical inputs. Have two reviewers independently label 30 answers. | Where judgments disagree, what the simpler approach missed, time to a decision. Revise ambiguous criteria. |
| Week 2 | Recruit ten external maintainers with recent launches or docs changes via developer communities and direct introductions. Get one actual buyer question and one exclusion from each. | At least six complete a baseline, typical setup under 15 minutes. Track setup failures and why. |
| Week 3 | Ask maintainers to choose one change or reject the finding. Offer the $9 managed check with a specified follow-up date. | At least four use the result to make a concrete decision and three pay with their own money. Record whether the free alternative would have sufficed. |
| Week 4 | Repeat matched prompts after verified publication. Allow more time when publication slips. Ask users to initiate another task without coaching. | At least two start a second check independently. Track refunds, manual minutes and per-order costs. Follow renewal over 60 days. |

These are proposed decision gates for a small pilot. If a plain agent with existing tools reaches the same decision just as quickly, publish a recipe or plugin. If maintainers pay only for interpretation, test a higher-priced service. If collection sells repeatedly and support fits the budget, build the hosted runner. Defer a portal, CMS, general SEO suite, proprietary crawler and elaborate multi-tenant infrastructure until that evidence exists.
