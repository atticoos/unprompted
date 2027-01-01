# Product brief

Working direction · 1 January 2027

**The discovery strategy belongs in the product's repository.** A maintainer should be able to describe who the product helps, when it is a good choice and what evidence supports those claims. Their existing agent should be able to use that description to measure discovery, propose a change and check what happened afterward.

This document records our current product judgment. The [opportunity assessment](opportunity.md) records the research that informed it. Specific prices, quotas, file formats and providers are proposals until tested.

## Who we are building for

Start with a technical founder or maintainer who owns the product, documentation and website, works with a coding agent, and occasionally needs an answer after a release. They can change the product today. They have little reason to buy a large monthly marketing bundle to investigate one question.

They need to know whether a buyer can discover a useful capability, whether the assistant explains it accurately, and whether a change is worth making. A recommendation to leave a good page alone is a useful result.

The longer-term ambition is an SEO and generative engine optimization (GEO) specialist inside the user's workspace. Start with assistant answers. Bring in search, traffic and activation evidence when it helps resolve a specific question.

## The experience we want

> We shipped a new feature. Can someone who needs it find us? Show me the evidence and suggest one improvement. Keep the assessment under $5.

1. The agent reads the repository and proposes buyer questions, relevant product facts and a case where the product would be a poor fit. The maintainer reviews the assumptions in a diff.
2. The toolkit estimates the run and identifies the collection methods. If it cannot respect the budget, it offers a smaller run or stops.
3. The toolkit asks independent assistants the buyer questions. The agent reviews the original answers and citations against the declared facts.
4. The agent explains what the answers missed, where the evidence is weak and which change might help. It uses the workspace's existing editing and review workflow.
5. After publication, the team repeats the assessment under comparable conditions. The next agent session can recover the original question, baseline, change and outcome.

The maintainer can complete this cycle without a vendor account for our service or a visit to a portal. Live providers may charge for their own services.

## Principles and their consequences

### Make discovery strategy reviewable

A versioned GEO manifest gives the team a shared description of audiences, capabilities, evidence and buyer scenarios. Keep negative controls in the assessment plan. A feature PR can change that strategy alongside its documentation. Another agent should be able to pick it up without reconstructing a chat thread.

Keep provider selection, credentials, storage and execution budgets separate from product intent. Keep sensitive research private. A repository-owned strategy does not require publishing it. The manifest is input to our tools. It works even if no consumer assistant knows the format exists.

### Work through the user's agent

Skills teach the investigation method. A reusable engine collects and records evidence. The CLI and MCP should expose the same operations so a person, agent or scheduled job can reproduce a run. The user's agent already knows how to inspect the code, edit a guide and prepare a PR. An optional web interface can help people share and explore results.

### Reward appropriate discovery

A product can be mentioned and still be a bad recommendation. It can also be absent because the assistant never described the relevant approach. Measure those cases separately. Include questions where recommending the product would be a mistake.

Keep expected answers and private product context out of blind trials. Distinguish first answers from prompted follow-ups, and consumer app observations from API responses. Show counts, failures, citations and uncertainty. A handful of sampled answers cannot establish audience reach, revenue impact or the cause of a change.

### Let users carry their history with them

Separate observations from evaluations. Preserve what was asked, what came back, the collection conditions and the manifest revision. Record the interpretation and rubric version separately so old evidence can be reassessed without buying another run.

The team can commit reviewed findings and experiment plans. Raw transcripts stay private by default. Users should be able to read, export and move their history. The default storage location and synchronization model remain open.

### Let payment follow demonstrated value

The open-source path should support a complete baseline, intervention and retest. People can bring their own provider keys, import observations or eventually buy managed collection without committing to a subscription.

Hosted history is a promising first recurring service. A useful free allowance could cover months of real work. As usage grows, offer more storage, scheduling or shared access independently of provider spend. Warn before a limit, preserve read and export access, and let users move elsewhere. A free user who never upgrades can still be a successful user.

## First test of the idea

RelayRunner is the first customer. Its product facts and scenarios belong in its own manifest. The general toolkit must also work for an unrelated product.

| Buyer situation | What the assessment should distinguish |
|---|---|
| A team wants to keep running CI as hosted allowances run out. | Does the assistant explain automatic switching at configured limits? Does it independently find a suitable product? Does it avoid promising a zero bill? |
| A billing suspension has already blocked an account. | Does the assistant correctly direct the user to resolve billing? A product pitch here would count against us. |

Start with a draft manifest, an initialization skill and saved observations. Compare the result with a maintainer using an existing tool and an agent on the same evidence. Add a budgeted live run and a publication-linked retest. Defer the hosted service, dashboard and content automation.

**The first slice succeeds** when a fresh agent can explain a finding from original evidence, help the maintainer decide what to do, and revisit the decision after publication without this conversation. Repeat on an unrelated repository without changing the toolkit. If a skill and existing tools are sufficient, ship that smaller solution.

## Questions to resolve with evidence

| Question | Cheapest useful test |
|---|---|
| What belongs in a minimal manifest? | Draft one for RelayRunner and one for an unrelated product. Remove fields that never change a decision. |
| Which work needs a custom engine? | Replay the same assessment with existing collectors and compare missing evidence, review time and cost. |
| Where should measurements live by default? | Resume a local assessment from a second machine and a CI job. Identify what must travel, what can stay local and what needs access control. |
| What would users pay for first? | Offer a prepaid run and optional hosted history separately. Observe repeat use and actual purchases before choosing prices or limits. |

## Keeping this brief current

Update this file when a pilot changes our understanding of the user, the product promise or a principle. Record the evidence and date with the change. Keep implementation details in the relevant specification once one exists. Use Git history to recover earlier positions.
