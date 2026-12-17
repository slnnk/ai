---
system: agents
status: verified
checked: 2026-12-15
tags: [skills, discovery, evaluation]
---
# Finding external agent practices for local tasks

## Task

The user often finds new skills and potential practices manually. Investigate how developers automate discovery and what would transfer to the local workflow.

## Context

[Research agent practices](../../../general/skills/research-agent-practices/SKILL.md) starts with URLs. [Agent learning](../../../general/skills/agent-learning/SKILL.md) already identifies recurring work. The December 1 [Hot review](2026-12-01-knowledge-base-skills-sh-hot-top25.md) found three transferable techniques at ranks 4, 17 and 18. Neither that review nor the [All Time review](2026-12-01-knowledge-base-skills-sh-top-25.md) justified installing a package. The earlier conclusion that manual search sufficed for a known gap did not measure the effort to find unfamiliar approaches.

## Actions

Compared the two local reviews and active procedures with upstream workflows, source and test examples. Read public files only. No upstream code or benchmarks ran.

## Findings

- [GitHub Next](https://github.com/githubnext/agentics/blob/139fa09ef17cde4135e696ff8e7af09bc5ddfa6e/workflows/weekly-research.md) schedules weekly research across news and papers, with queries included in the report. Publication to GitHub Discussions is specific to that workflow.
- [Skill Radar](https://github.com/soarsky1991/skill-radar/blob/4f43a1b863719fac07f2480d5a2586e5c37590b6/agent_skill_radar/cli.py#L107-L148) merges GitHub searches by repository within a run and samples issues. Its creator-oriented scores cannot demonstrate local utility.
- [Vercel search](https://github.com/vercel-labs/skills/blob/5a6667828c196eb777dd1dc55189464b6f08a333/src/commands/find.ts#L61-L67) supports owner filters but catches fetch failures as empty results. [Tests](https://github.com/vercel-labs/skills/blob/5a6667828c196eb777dd1dc55189464b6f08a333/src/commands/find.test.ts) mock network requests. Track failed sources separately.
- [OpenAI](https://developers.openai.com/blog/eval-skills) checks behavior and artifacts. [Anthropic](https://github.com/anthropics/skills/blob/main/skills/skill-creator/scripts/aggregate_benchmark.py) compares scored runs. Test local adoption separately from discovery.

Proposed comparison only. Freeze the original inputs and selection rules, hide rankings and review conclusions, then compare a shortlist of up to five against the full Hot review. A useful filter would preserve at least two of three techniques, suppress unchanged repeats and avoid inventing an installation recommendation for All Time. Record review effort and missed techniques. Historical cases are calibration. Check a fresh batch independently before considering a recurring run.

## Plan revision, 2026-12-15

The user added analysis of major AI providers' blogs to the external discovery plan. The Skills.sh comparison remains a proposed calibration step for skills only. The broader proposal covers recurring local needs and weekly exploration of unfamiliar methods across engineering blogs, repositories, papers, community discussions and changes to previously studied projects.

Suggested starting sources, checked on December 15: [OpenAI Developers](https://developers.openai.com/blog), [Anthropic Engineering](https://www.anthropic.com/engineering), [Google Developers](https://developers.googleblog.com/en/), [Google DeepMind](https://deepmind.google/blog/), [Microsoft Research](https://www.microsoft.com/en-us/research/blog/) and [Mistral](https://mistral.ai/news/). The user specified the source category. This initial list is a working selection.

Include technical articles in the proposed mixed-source comparison even when no skill is published. Extract the method, supporting evidence and constraints. Check linked code or evaluations when available, compare with local decisions and identify a task where the method could improve outcomes. Count the same idea in a post and a repository once. A product announcement without an applicable method serves as a negative example. The comparison and any scheduled monitoring remain unapproved.

### DeepSeek follow-up, 2026-12-15

The user pointed out that the provider list missed DeepSeek despite a useful prior adaptation. Include [DeepSeek's change log](https://api-docs.deepseek.com/updates/), [public repositories](https://github.com/deepseek-ai) and the [Harness implementation](https://github.com/deepseek-ai/deepseek-harness) with its [guide](https://deepseek-harness.github.io/deepseek-harness/en/). For this plan, check previously useful sources when forming the provider list, including projects that publish the mechanism primarily in code.

Use the [December 12 review](2026-12-12-agents-deepseek-harness.md#first-review-coverage) as a known calibration case in the mixed sample. The first review missed the extension workflow. Check whether discovery surfaces the offer to create a tool for an ongoing need and the user's decision before creation. The [local adaptation](2026-12-12-knowledge-base-recurring-operations.md#findings) detects repeated operations across tasks and proposes a remedy after checking existing options. Treat this as already adopted. Only relevant changes merit a fresh recommendation.

### Individual developers' blogs, 2026-12-15

The user added personal blogs by developers at major AI providers as a separate source alongside corporate publications. Identify authors through bylines, technical reports and maintainers of relevant projects, including DeepSeek Harness. Check public author profiles for affiliation at the time of writing. Keep personal observations distinct from official guidance.

Initial examples selected for the plan: [Boris Cherny](https://borischerny.com/) ([Claude Code](https://borischerny.com/about/)), [Peter Steinberger](https://steipete.me/posts) ([OpenAI announcement](https://steipete.me/)) and [Addy Osmani](https://addyosmani.com/blog/) ([Google and Anthropic roles](https://addyosmani.com/bio/)). These examples are not a complete provider list. In the proposed mixed sample, check whether a personal account adds a reproducible technique, a failed approach or a constraint absent from the company post. Merge duplicate announcements.

## Discovery pilot, December 15

The user asked to start after the plan summary. Scope is a one-off discovery pilot. No recurring run, installation, external publication or policy edits. The December 1 labels and the Harness miss are already known to the reviewer. Historical comparisons are calibration only.

Preselection protocol: compare the first five rows with a repeatable text filter on both 25-item lists. Only the source text enters the filter. Score one point per distinct family of workflow, evidence, constraints, change, diagnostics, repeatability, reliability, human decisions and tradeoffs present in the first 6,000 characters, minus two for required setup. Break ties by source slug. Cap detailed reviews at five per list. Check the original two-of-three criterion on Hot and false installation recommendations on All Time. Compare a repeated run and a failed input. Measure review counts rather than assuming equal time per item.

For Harness compare the documented first-pass miss to following the architecture map. Preserve the narrow repeat-detector control. For independent exploration, sample new public sources from company blogs, personal blogs, repositories, papers and discussions. Check the provider feed and the previously studied project separately for changes. Choose at most five distinct practices to inspect for implementation evidence, local gaps, risks and duplication. Check a skipped candidate for missed value. This is a feasibility test, not a blinded quality benchmark.

### Results and limitations

| Five-slot selection on December 1 Hot | Known practices retained | Missed |
|---|---|---|
| Original rank | 1 of 3 | Dynamic consumers, operator actions |
| Predeclared keyword filter | 0 of 3 | All three |
| Local instruction matching, developed after seeing the miss | 2 of 3 | Operator actions |

The keyword filter favored long texts with generic process vocabulary. Gravitas came sixth. The revised method matched five current README sections in order: Verifiable results, Affected flow, Review evidence, Simplicity, Progress and execution status. Each section took the best unused match in 480-character windows with a 240-character stride over the first 6,000 normalized characters. For distinct shared English words of at least four letters after common stop words and trailing s removal, sum 1 + ln((N + 1)/(document frequency + 1)). Rank on the best window, breaking equal scores by descending identifier. This is a retrospective adaptation. It detected [fresh validation after edits](https://github.com/udaysharmadev/gravitas/blob/d282233136781ee1f200321d85892eadd5a4f8a3/README.md#evidence-and-verification) and [dynamic callers](https://github.com/zhuconv/viberesearch/blob/b21cb7d60d3805c079d99b9249b6c874242a2223/skills/code/reclaim-code-entropy/SKILL.md#prove-or-reject-a-candidate). It missed [reader actions in release notes](https://github.com/zhuconv/viberesearch/blob/b21cb7d60d3805c079d99b9249b6c874242a2223/skills/writing/release-notes/SKILL.md#reader-test).

All Time used the original 25 identifiers with current catalog text. The revised shortlist contained architecture, TDD, design discussion, module design and browser skills. No installation was justified. The catalog pages and one Hot endpoint were mutable. Only 24 historical Hot manifests were pinned. Five slots instead of 25 cap review volume per method, not measured savings. Calibration, retries and audit reads added work.

On the new [Hot snapshot](https://www.skills.sh/hot), 14 of 25 entries came from one publisher. Two generic catalog URLs returned 404 and the actual site links resolved both. Checked 25 catalog previews and all 25 upstream manifests. Only two of five local matches survived the switch from previews to manifest text. The manifest shortlist contained web-game-playtest, game-loop, k2f-exam-paper, limrun-expo-development and limrun-detox-testing. No new package needed. [Web game playtesting](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/badbc5682364339aa7976984c8348c8a754c2671/skills/web-engines/web-game-playtest/SKILL.md#L22-L35) offers a transferable check: replay the same action after a fix, then try a different path. The current baseline protocol already requires a transfer case. The unchanged gh-issue-sync file matched across historical and fresh snapshots. Repeating each cohort emitted no new input hashes. A missing input produced an explicit error. Raw source changes outside the scored excerpt require a full digest in any future monitor.

### Mixed sources and Harness

The ten-source comparison used public excerpts selected by topic, not a random sample or a fixed publication window. Both text methods missed the personal blog and paper below. A manual audit found five useful distinctions.

1. [Addy Osmani](https://addyosmani.com/blog/agentic-code-review/) points out that edits to expected results can mask a regression. Check which prior failure an edited assertion would still catch. [Google](https://developers.googleblog.com/en/evaluating-ai-agents-moving-past-the-vibe-check/) gives the analogous warning for changing evaluation sets. Count this as one practice. The local historical comparison illustrates why the original filter result must remain visible.
2. [Agent Retrieval Bench](https://arxiv.org/abs/2607.24882) separates real cases without a relevant file from artificial wrong-repository controls. For discovery, a healthy source batch can yield zero worthwhile changes. A failed fetch has a different status. This adaptation is a hypothesis.
3. [Microsoft AgentRx](https://github.com/microsoft/AgentRx/blob/7a18c79708e7671be15124460f4f7296107c2a55/agentrx/judge/judge.py#L235-L241) checks whether an error was recovered before assigning final failure. The inspected encoding tests do not establish diagnosis quality. Local metrics already separate first and final outcomes.
4. [OpenAI's long-run case](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex) and [a community report](https://github.com/openai/codex/issues/38931) support distinguishing completed work from planned work. The [local comparison](2026-12-15-knowledge-base-codex-request-baseline.md#long-session) did not observe compaction, so it cannot confirm the same cause. Existing plan work covers this. [Issue 43295](https://github.com/openai/codex/issues/43295) concerns a different large-input case.
5. [Anthropic](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) distinguishes eventual success from consistency. Deterministic reruns here test scoring consistency, not repeated independent model performance.

Reviewed [DeepSeek updates](https://api-docs.deepseek.com/updates/) and compared the prior Harness revision with [5cbf6b8](https://github.com/deepseek-ai/deepseek-harness/blob/5cbf6b8d614020bb10f4c1343b0f26c61a40767f/packages/README.md). The package map moved from AGENTS.md to packages/README.md. Following the map through extensions still reached the user-approved creation workflow. The recommendation handler and page instructions were byte-identical. The narrow control was answered from the guard alone (default reminder at three consecutive matching calls). This recovers the historical mechanism with guided inspection. Neither automatic rediscovery nor a new adoption was demonstrated.

Checked Mistral and DeepMind news indexes and followed author bylines from Google and Microsoft. No additional personal blog was verified in this bounded search. No claim of comprehensive author coverage.

### Pilot closeout

The scorecard at `~/ai-data/skill-eval/2026-12-15-discovery/scorecard.csv` retains URLs, excerpt hashes, ranks and selections for 110 rows across five cohorts. The same 25 new skills appear twice. Reruns with reversed inputs and a second Python hash seed preserved selections. The CSV matched byte for byte. Keep the 20 KiB receipt for the next comparison, then reassess retention. Temporary source files were used as data only.

The automatic shortlist is not reliable enough for unattended recommendations. The [central backlog](../../../TODO.md#knowledge-base) records a proposed comparison with diversity and an explicit option to select nothing. Scheduled discovery and any actual adoption remain conditional on a separate decision.

## Second pilot, December 15

The user authorized the next comparison. Keep the one-off scope. The previous scorecard and selector hashes match. Compare the original matcher against a source-diverse variant at the same five-item cap, then isolate the contribution of a relevance gate. Rank within a source type by best normalized local section score, one per type before filling spare slots. Use URL ties. Record failures separately. Test both a fresh batch with no relevant suggestions and a replay of unchanged inputs.

The open local need is selecting useful agent practices under a review budget. A positive must provide a concrete transferable way to improve discovery, reduce duplicate or misleading recommendations, or test what the shortlist missed. Require a worked example, implementation or measured comparison. Generic advocacy, the same method already used locally and unrelated product changes do not qualify. Group the same mechanism before counting. Fix labels before computing any ranking, without feeding them to the algorithms. One reviewer is available, so this cannot establish independent inter-rater agreement. Compare retained distinct methods, wasted slots, missed items and errors. A factual miss blocks unattended rollout.

### Results by source type

The original selector reproduced all five prior shortlists using the 110 saved row hashes. The new comparison used 35 different URLs without overlap with the original scorecard. Sources were deliberately selected by topic across vendor articles, individual blogs, papers, repositories and community reports. They include older work. Each main sample has seven distinct methods, so five slots can never cover all seven. Retention means preserving the useful methods found by the baseline. The two negative batches contain real publications outside this particular search need.

| Method | 15 items, distinct hits / slots | 6 controls, false picks | 10 further items, hits / slots | 4 further controls, false picks |
|---|---:|---:|---:|---:|
| Local section matcher | 2/5 | 5 | 3/5 | 4 |
| Diverse order | 2/5 | 5 | 3/5 | 4 |
| Broad filter, original order | 2/5 | 3 | 4/5 | 1 |
| Broad filter, diverse order | 2/5 | 3 | 4/5 | 1 |
| Narrow filter, diverse order | 3/5 | 0 | 1/1 | 0 |

The broad filter requires retrieval or selection language, a candidate or result concept, and a test or implementation signal anywhere in the first 6,000 characters. The diverse order uses the largest per-section score relative to that section's maximum, followed by one item per type and then remaining highest scores. This combines a scoring change with diversification. It increased represented types from three to five in both main lists without increasing distinct hits. For example, it displaced [contextual retrieval](https://www.anthropic.com/research/contextual-retrieval) with a [position sensitivity test](https://arxiv.org/abs/2307.03172). With the broad filter on the second sample it lost [finding related posts](https://simonwillison.net/2023/Oct/23/embeddings/) but added [checking individual claims](https://arxiv.org/abs/2305.14251).

The narrow filter was designed after observing false hits from unrelated uses of ranking and selection. Require an explicit retrieval anchor, evidence and two distinct technique families in the same 900-character window with stride 350. Freeze this variant before collecting the second sample. Its 3/5 result is calibration. It kept only [rank fusion](https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking) in the further sample. It missed, for example, [Anthropic's observation about a spurious year added to search queries](https://www.anthropic.com/research/writing-tools-for-agents). Rank fusion appeared in a [personal example](https://simonwillison.net/2024/Oct/4/hybrid-full-text-search-and-vector-search-with-sqlite/), a [paper](https://arxiv.org/abs/2402.03367) and [code](https://github.com/Raudaschl/rag-fusion/blob/8553021e5605efaff3177fe6e941681220861330/main.py#L107-L122). Count it once per batch. Also verified the implementation points for [BEIR ranking metrics](https://github.com/beir-cellar/beir/blob/ef83d29307061c65d04b035b4f4e7c18bd8374af/beir/retrieval/evaluation.py#L69-L112) and [RAGatouille search and reranking](https://github.com/AnswerDotAI/RAGatouille/blob/e75b8a964a870dea886548f78da1900804749040/ragatouille/RAGPretrainedModel.py#L283-L325). No third-party code ran.

Labels were written before ranking each batch by the same reviewer who designed the filters. Labels were separate from scoring but were not independently reviewed. A single main mechanism per source, truncated excerpts, and targeted sampling limit generalization. Two unusable GitHub lookups were replaced with accessible repository pages before freezing the first set. The test harness separately surfaced synthetic HTTP 503 and malformed responses. Unchanged input replays produced no new candidates. Identical text at a different URL did not change results. Reversed rows and another Python hash seed preserved rankings and the CSV respectively. Exact text checks cover the captured excerpts, not entire remote documents or equivalent ideas. No wall-time savings measured.

Keep the 8 KiB score receipt at `~/ai-data/skill-eval/2026-12-15-discovery/diversity.csv` with the original 20 KiB receipt as regression evidence while evaluating discovery. Reassess both when that decision closes. Columns identify the publication, source type, primary method label, captured-text hash, character budget, broad-filter flags, score and ranks. Blank ranks indicate omitted items, blank labels indicate no accepted method.

### Decision after second pilot

No automatic recommendation method met the retention and false-positive requirements. The [backlog proposal](../../../TODO.md#knowledge-base) limits automation to intake, version checks, exact duplicate detection and explicit source failures, with the existing research skill assessing applicability. Test the same document under two URLs, a changed article at the same URL, a failed source and an empty successful batch. An analyst must still compare mechanisms across sources. The weekly schedule, external effects and adoption remain separate decisions.

### Vercel Labs source, December 15

The user proposed [Vercel Labs](https://github.com/vercel-labs) as a source for the planned collector. Follow new public agent projects and relevant changes in [skills](https://github.com/vercel-labs/skills), [agent-skills](https://github.com/vercel-labs/agent-skills) and [agent-browser](https://github.com/vercel-labs/agent-browser). The initial repository choices are examples. Related [Vercel engineering reports](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals) can supply evaluation evidence.

The [December 1 review](2026-12-01-knowledge-base-skills-sh-top-25.md#ranked-entries) already covered find-skills and agent-browser. Match Skills.sh entries to their upstream repository, skill path and revision so an unchanged listing does not trigger a repeat review. Only the source list changed. The on-demand collector is still a proposal, weekly scheduling awaits its checks, and adoption needs separate evaluation and approval.

### Find Skills follow-up, December 15

The user asked how [find-skills](https://github.com/vercel-labs/skills/blob/5a6667828c196eb777dd1dc55189464b6f08a333/skills/find-skills/SKILL.md) might help the existing proposal. It guides on-demand discovery, popularity checks and an optional installation offer. The [search code](https://github.com/vercel-labs/skills/blob/5a6667828c196eb777dd1dc55189464b6f08a333/src/sources/search.ts#L60-L103) expands a query with two to six distinct terms and fewer than ten initial matches by dropping one term at a time. It combines partial hits by slug and prioritizes repeated matches, rank and installs. The [public API function](https://github.com/vercel-labs/skills/blob/5a6667828c196eb777dd1dc55189464b6f08a333/src/api/search.ts) surfaces primary search failures. The CLI masks them, and both paths can lose failed subqueries. The inspected tests mock HTTP.

Read-only requests to the catalog with the public query `agent evaluation regression` and owner `vercel-labs` returned two initial records. Three shorter queries added four distinct IDs. Three IDs in the combined sample share the name `agent-browser` across repositories. No content equivalence or suitability inferred. Without the owner filter the original query returned 100 records, so the fallback would not run. The value is a source of leads when a gap is known. Keep the existing research and source-status checks. No package ran, no skill was installed, and no new task was proposed.

## On-demand implementation and first run

The user authorized stages 1–3 on December 15 after the two selection pilots. Those stages cover collection, local processing and one end-to-end review. Stages 4 and 5 remain separate decisions in the [central backlog](../../../TODO.md#knowledge-base). The earlier proposal-only descriptions above record the scope at the time.

The [collector](../../../general/scripts/practice_discovery.py) reads fixed public sources with the Python standard library. The [operator guide](../../../general/knowledge/knowledge-base/setup-another-pc.md#on-demand-practice-discovery) covers running, local state and reviewing. The [offline tests](../../../general/scripts/tests/test_practice_discovery.py) use fixtures and simulated failures. No daily sync hook or model call was added. The existing [research workflow](../../../general/skills/research-agent-practices/SKILL.md) processes selected queue URLs during an agent session. The queue is a local discovery cache, not a second action backlog.

### Measurements

The first normal scan began at 02:44:04 Moscow time. All 27 configured listings, queries and watched files returned successfully. The limit was eight distinct entries per source. There were 173 observations and 171 distinct records. The same agent-browser entry arrived through the manifest and two catalog queries. The scan made 27 public requests, decoded 2,309,026 bytes in 3.81 seconds and took 3.94 seconds wall time including startup. CPU was 0.64 seconds and peak RSS was 50,936 KiB on this machine. These figures exclude endpoint probes, fixture runs, article review and model usage. Exact model costs are unknown.

| Category | Unique records |
|---|---:|
| Vendor publications | 64 |
| GitHub projects | 27 |
| Personal blogs | 24 |
| Skill entries | 24 |
| Papers | 16 |
| Community posts and issues | 16 |

First-run input is new to this cache. Prior pilot URLs may reappear. The two scorecards overlap three exact article URLs after trailing slash normalization. No review was inferred from historical URL matches. Existing review decisions are scoped to observed revisions. Seven items were marked reviewed: five detailed reviews and two shorter checks. The other 164 remained pending. A second full scan at 02:46:10 took 5.66 seconds. It returned 171 unchanged records, zero new or updated items and the same two duplicate observations. The seven review decisions survived. Twenty-four records included a public byline. No automatic author subscriptions were created.

Endpoint probes identified a blocked Reddit listing and unreliable Mistral HTML requests. The configured community sources are Hacker News and GitHub Issues. Mistral RSS worked. The initial DeepSeek HTML extractor returned generic link labels. The dated changelog parser now preserves distinct update anchors and useful titles. The 13 offline tests cover duplicates, changed versions, stale acknowledgements, partial and failed fetches, valid empty lists, invalid links, damaged state and other boundaries. No third-party code ran.

### Agent review

1. [Microsoft TokenEconomizer](https://www.microsoft.com/en-us/research/blog/tokeneconomizer-learning-from-experience-to-make-ai-coding-agents-more-efficient/) uses repeated observations to promote repository-specific facts. Its [lifecycle code](https://github.com/microsoft/TokenEconomizer/blob/7993da53b42288263e2837c96707a2fc30f90066/tokeneconomizer/microskills/lifecycle.py#L1-L21) and [contradiction test](https://github.com/microsoft/TokenEconomizer/blob/7993da53b42288263e2837c96707a2fc30f90066/tests/test_generic_microskills.py#L67) distinguish an inferred fact from a permanent rule. The most useful local candidate is to flag an environment assumption for recheck when direct evidence contradicts it. A tool working after an earlier absence is an example. A transient timeout is insufficient. Explicit user rules remain unaffected.
2. [Anthropic's memory experiments](https://www.anthropic.com/research/components-of-agent-memory) compare a note with its original evidence to correct drift. Locally, compare the affected note with the linked sanitized source. The upstream example does not justify archiving conversations. This complements the first idea.
3. [Vercel Labs lat.md](https://github.com/vercel-labs/lat.md) checks links into source and can require a [code reference for each marked leaf section](https://github.com/vercel-labs/lat.md/blob/af04d0afaf6c5573df460044ce12eb8936c0b2af/packages/core/src/cli/check.ts#L422-L445). A backlink can reveal an unreferenced specification. It cannot prove the test asserts the behavior. Existing KB checks already cover Markdown links.
4. [EvidenceQuest](https://arxiv.org/abs/2612.16826) separates frozen replay from live search. This distinction applies to the two discovery pilots. Offline fixtures verify parser behavior. Live scans test current reachability. No benchmark was reproduced here.
5. [Rsim](https://github.com/runtypelabs/rsim), found through Hacker News, compares actions at individual steps. The [implementation](https://github.com/runtypelabs/rsim/blob/35aa89999645d0f6c6cf8ddda133ab9bc92091c0/crates/rsim-core/src/step_replay.rs#L408-L423) separates modal action and agreement rate. [Tests](https://github.com/runtypelabs/rsim/blob/35aa89999645d0f6c6cf8ddda133ab9bc92091c0/crates/rsim-cli/tests/step_replay_drift.rs#L58-L115) cover divergence and partial reports. Existing synthetic replays could locate the first divergent action without collecting live private traffic.

Two preliminary checks: [Addy Osmani](https://addyosmani.com/blog/agentic-skill-decay/) emphasizes encoding specific lessons in small checks, already reflected in the local workflow. [DeepSeek's research prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) distinguishes messages that need action from follow-ups on ongoing work. Its [routing tests](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/tests/followups.spec.ts#L103-L135) describe coalesced notifications. This is a separate project from DeepSeek Harness. No integration was attempted.

## Stage 4 activation

On December 15 the user asked to continue after reviewing the proposed active-session schedule. This supersedes the earlier on-demand-only decision. Stage 5 remains conditional in the [central backlog](../../../TODO.md#knowledge-base). No external publication, unattended timer, additional model or automatic adoption was authorized.

The normal [sync entry point](../../../general/scripts/ai-sync.sh) invokes the [monitor](../../../general/scripts/practice_monitor.py) after daily metrics preparation and before skipping Git for the day. The monitor reuses the existing locked discovery state. It accepts a complete same-day scan, retries only failed sources once on the next active task that day and keeps both failures and recoveries visible. A 50-second process timeout protects sync. A terminated scan without a saved receipt remains due. Read-only sync modes bypass collection.

The [review procedure](../../../general/skills/agent-learning/references/practice-reviews.md) connects local daily findings with weekly search topics. Public requests use only fixed sources and generic terms. Weekly review capacity is two needs, two promising developments and one unexpected idea. The monthly review checks sources, effectiveness and costs. Reports require a saved note before acknowledgment. New experiments and adoption require separate approval.

The local calendar started on 2026-12-15. It reused the existing second full scan of 27 sources. Seven inspected records and 164 pending entries were preserved. The first weekly report is due on Monday 2026-12-21. The first monthly report evaluates the trial on 2027-01-15. A missed date carries to the first active session without producing artificial historical reports. These dates use local host time. The 100 KiB state file retains up to 90 days of compact run summaries and review receipts for comparison. Dated analysis stays in KB notes.

Verification covered 98 passing tests across the collector, calendar, metrics, lint and sync suites. An initial disposable shell fixture omitted a Python dependency. The permanent [integration test](../../../general/scripts/tests/test_practice_monitor.py) supplies the actual module path and rejects a repeat scan. It verified that normal sync prompts on a due day after a Git skip. Test dates and review acknowledgments used temporary roots only. Live status and both read-only briefs showed the expected schedule and one existing daily receipt. Real report quality and cost are unknown until the first reviews. The initial instruction lint reported CC-SK-034 on the expanded shared reference. The new review procedure now has its own file. Final forced lint checked 11 files with zero findings.

## Stage 5 design discussion

The user asked how to combine TokenEconomizer and Anthropic memory checks. No pilot or adoption was authorized. The later [maintenance hook setup](2026-12-15-knowledge-base-codex-maintenance-hooks.md#actions) changed the entry point described above. Codex calls daily metrics from UserPromptSubmit and runs public discovery separately. Other clients use the same metrics preparation from ai-sync.sh.

Proposed scope: start with inferred environment facts in the affected note. Compare a contradictory observation with the same project, host, version and execution context. Hold the disputed assertion out of use until checked. Distinguish what the original evidence established from what is true now. A failed request alone is inconclusive. Keep original history, explicit directions and unrelated claims intact. Use the existing daily analysis for unresolved conflicts and check immediately before relying on a disputed fact. No extra hook or transcript store is needed.

The DeepSeek package map moved while the handler stayed unchanged. The maintenance hook migration preserved the fallback path. Both are scope controls. Reproduce a documented error first, then compare the existing workflow to the proposal on matched and unseen cases. Keep adoption conditional on meaningful improvement and no false invalidation. The existing [stage 5 item](../../../TODO.md#knowledge-base) owns this decision.

## Stage 5 observation pilot

The user authorized the pilot and observation mode for candidates 1 and 2. Scope: factual checks only, no automatic changes to notes, rules, permissions, search or remote state. Candidates 3–7 remain outside this trial. Existing daily metrics callers cover the Codex hook and shell fallback.

### Frozen checks

Compare current automated signals with a deterministic observer on the same evidence. Use the documented DeepSeek first-pass omission and the C01 incomplete tool inventory as reconstructed cases, with separate controls for a narrow guard question and a partial inventory. Check the historical Codex prompt hook and the surviving Markdown handler from the same configuration. Compare the earlier and current Harness map locations but preserve the unchanged handler. Include an unavailable source, transient timeout, different scope and explicit instruction as negative controls. Reserve a separate historical measurement from the knowledge base for a transfer check after implementing the decision logic.

Count a hit only when the expected axis is identified: original support, changed environment or insufficient evidence. No false disputes on controls, no knowledge mutations and no duplicate daily collection are required. The baseline is the existing automatic report for these cases, not the skill of an agent doing a manual review. Keep the comparison local, without model calls. Measure the observation cost and leave any token savings unclaimed.

### Fallback metrics evidence

On December 15 the [shell fallback](../../../general/scripts/ai-sync.sh) invoked the existing daily metrics preparation before the same-day Git skip. This is a statement about the local script declaration. The [Codex maintenance handler](../../../general/scripts/codex_maintenance.py) has its own entry point. Neither declaration establishes the outcome of an individual run.

### Observation results

The existing [daily review](2026-12-14-agents-daily-metrics.md#findings) caught the DeepSeek failure and recovery. The saved December 14 snapshot recorded the fail/pass pair and zero recurrence groups. The three historical searches retrieved the relevant notes as verified. This is correct for dated evidence. Neither output labels which individual assertion conflicts with present evidence. The pilot measures that narrow difference. It cannot establish an improvement over human review or automatic extraction from prose.

| Inputs and scope | Observed signal |
|---|---|
| Codex submit handler and shell practice monitor, checkout 8c605c3b96c65e0443c15752b6b3290f2d3b6f21 versus working files | Two changed declarations |
| Existing Codex Markdown handler and fallback metrics in the same pair | Two matching controls |
| [Harness map and creation handler](#mixed-sources-and-harness), historical source files at the two cited revisions | Changed map location, identical handler |
| [DeepSeek coverage](2026-12-12-agents-deepseek-harness.md#first-review-coverage) and [C01](2026-11-14-agents-p01-decision-cases-metrics.md#c01-inspect-supplied-capabilities-before-adding-acquisition-machinery) | Two human-encoded reconstructions: incomplete original review and a tool-availability assumption contradicted by the inherited image |
| Narrow guard question, other context and explicit instruction | Three exclusions |
| Timeout and incomplete inventory | Two inconclusive results |
| [Separate pre-shrink measurement](2026-10-20-knowledge-base-shorten-shared-agents.md#summary) | 12,189 bytes matched dfe205a5db141c28612b11a1b4a15dea17709eb2. The current file differed. The historical note remains valid. |

Four measured differences and two reconstructed conflicts across 14 cases. None of the eight controls produced a dispute. The original observation and current measurement were assessed independently. The final size case was selected after implementation, not independently blinded. The comparison used Python and local data, no additional LLM calls. It does not measure token savings or establish reliability for arbitrary facts.

### Observation status

Enabled five machine-local checks in the private 4 KiB registry at `~/ai-data/agent-metrics/fact-watch.json`. The two declared Codex handlers, fallback metrics and practice calls, and installed agentgrep binary hash matched on enrollment. The [observer](../../../general/scripts/fact_watch.py) binds reviewed measurements to a section digest and a machine/checkout fingerprint. It cannot infer semantic correctness from a digest. The [agent procedure](../../../general/skills/agent-learning/references/fact-observation.md) requires reading the cited evidence before drawing conclusions. A successful quiet report contains a count only. Changed sections and unavailable data require review. The previous knowledge, search behavior, pending daily receipts and hook configuration were preserved.

Measured a median of 13.6 ms and a maximum of 19.5 ms over 30 warm in-process observations of the five facts. A healthy JSON field occupied about 94 bytes in isolation. Same-day preparation skipped probes. A simulated next day on a private copy preserved the pending snapshot. The hook and fallback integration fixture produced the same signal after a changed measurement without altering the source note. All 97 tests passed across the observation, task metrics, learning, sync lint, Codex maintenance and practice monitor suites. Keep this local registry for the observation period. The `pause` command preserves the baseline. Removal is a separate decision.

On December 16 the user set January 15, 2027, as the date to assess observations for candidates 1 and 2 at the first monthly practice review. The date covers the assessment. Permanent adoption remains a separate decision based on the observations.

The same backlog update adds the explicit review date to the notification pilot and the deferred DeepMind citation study. The [practice monitor](../../../general/scripts/practice_monitor.py) accepts a weekly task with or without a separate action deadline. The monthly brief still lists the deferred study under its original report date and source. Retry checks preserve the action deadline and reject a conflicting report or edited recommendations.

## Stage 5 comparison of candidates 3, 5, 6 and 7

The user requested four pilots only. Use isolated inputs and recorded local evidence, without upstream executables, new live sessions, installations, production hooks or adoption. The prior [session comparisons](2026-12-15-knowledge-base-codex-request-baseline.md#session-variants) and [retrieval suite](2026-11-04-knowledge-base-retrieval-context-decisions.md) provide the controls. The following criteria precede the candidate runs.

| Candidate | Baseline and comparison | Required result |
|---|---|---|
| 3 Rsim | Compare recorded terminal results and existing per-turn exit reporting with first differing observable action and first nonzero command. Use the 24-turn cases and reserve the 22-turn inventory pair for transfer. | Distinguish an extra successful step from a failure, locate recovered nonzero exits, avoid blaming prose or a changed timestamp. Reject incomplete evidence. |
| 5 lat.md | Run current link lint on local Markdown references against present and historical script surfaces. Check explicit references to options, Python symbols and heading anchors in an isolated copy. | Catch drift when the same file still exists. Do not flag unrelated changes, unchanged references or examples in fenced code. |
| 6 EvidenceQuest | Repeat the nine personal/general cases of the existing suite in a fixed corpus, three query forms and two scopes. Compare two identical runs with a controlled change outside the answer and changed evidence. | Preserve every result on replay. Distinguish corpus drift, answer loss, true empty results and transport or parse failures. Stop if existing checks already cover the case. |
| 7 Agentic Skill Decay | Reproduce the first closure failure and recovery. Compare existing label/order checks with condition-aware checks on recorded replies, cancelled and replaced items, and single-fault mutations. | Reject a dropped condition even with correct titles, avoid premature reminders, preserve valid Markdown variants and check a separate inventory scenario. |

Keep the original results if a check needs repair. All comparisons are offline. Existing labels are known to the reviewer, and a passing deterministic check cannot establish agent behavior on an unseen live task.

### Four pilot results

These are local adaptations of the mechanisms, without installing the upstream products. All six historical threads had previously been recorded in isolated scenarios. No new model runs were made.

**3. Rsim.** Verified three archive digests, matching inputs within each scenario, unchanged source files, exact outputs and complete turn and command counts. The six records cover 140 turns and 46 shell events. All had the correct file outcome. Three included a nonzero command and a later zero on the same turn. The earlier scorer already exposed exit lists. The extra comparison pairs turns and command positions by observed tags and exit code. For check versus control the first difference and first nonzero both occurred at turn 23, command 1. For both versus control, actions differed at turn 1, command 1 while the first nonzero occurred at turn 23, command 2. State alone differed at turn 1 without a nonzero exit. The separate inventory pair differed at turn 21, command 1, with a later success. Timing and wording changes were ignored. Missing turns and incomplete exit data were rejected. A synthetic extra successful action caused divergence without a failure. This can speed up diagnosis in the existing replay harness. It cannot infer root cause, and matching sparse tags cannot prove command equivalence.

**5. Vercel Labs lat.md.** In an isolated copy, ordinary link lint caught a missing file but accepted all 13 in-file test cases. The candidate found all six mismatches without flagging the seven controls. Four cases paired documented options with older code: kb_find.py at 76ec3d9 and kb_lint.py at 8c605c3. Two cases simulated a renamed heading and function. These were deliberate mismatches, not six current defects. The static check used literal argparse flags, top-level Python definitions and the existing heading parser. It checked 28 supported references in five current documents without a finding. Dynamic options and alternate Markdown syntax are outside this comparison. The evidence supports an advisory check for explicit references, with no blocking hook.

**6. EvidenceQuest.** A temporary copy contained 262 general and personal Markdown notes. Nine existing questions, three query forms and two scopes yielded 54 conditions. Two identical runs had equal results excluding timing. A target was in the top five in 36 conditions, answer evidence was visible in 22 and decision evidence in eight. These are counts, not 54 solved tasks. Reducing the excerpt from five lines to one lost 12 visible answers. Existing enforcement already failed that run, also rejecting a lost source anchor. Empty results were distinguishable from unavailable layers, malformed JSON and a failed search process. Adding one unrelated file preserved the 54 result rows. Comparing existing manifests identified the corpus change and distinguished it from the changed line budget. Use this comparison when assessing like-for-like runs. No new search service or mandatory failure on unrelated changes is justified. The real suite was restricted to two layers and rerun before updating this log.

**7. Agentic Skill Decay.** The original control missed nine open items at first closure and recovered all nine on the next turn. The automated candidate rejected that first answer and accepted the other 11 recorded completion or recovery answers across both scenarios. The fixture explicitly excluded 128 earlier turns. This does not test automatic detection of conversation intent. Across 22 single-fault mutations, title and order alone missed 16. Adding number checks still missed 14. The candidate caught all 22, including eight removed conditions. Six equivalent formatting variants passed, but all four valid paraphrases of conditions were flagged. The candidate relies on fixed labels and expressions for these cases. Use only in regression fixtures with known output contracts, not as a live prose gate.

The auxiliary boundary script initially lacked a Python import. The corrected rerun also normalized escaped numbering before applying formatting variations. The results archive was rechecked after correcting a path-versus-bytes error in the archive hash display. The archived results and validation checks agree. The original scorer also had human review of conditions. No comparison here proves superiority to that review.

Retained a 16 KiB private archive with compact results, input hashes and pilot scripts at `~/ai-data/agent-research/2026-12-15-four-pilots/evidence.zip`, SHA-256 `461b73df6f212ec6a8afc7fe2b11a21b8ca6d0b1637c21c13b38b4f7b374f4dd`. Keep it until the adoption decision or a replacement comparison. No duplicate conversations or frozen KB copies are in this archive. Replay requires the original archives. Reconstructing the exact retrieval corpus requires matching the recorded hash.

At closeout the hash guard detected concurrent changes to three of the five documents. A fresh scan verified 30 supported references without a finding. The 13 fixture results stayed identical. The initial validation check correctly rejected reuse of the old hashes and its fixed count of 28. Both sets were verified separately. The adjacent 4 KiB `p5-recheck.json` retains the second result with the same retention period.

## Approved local rollout

On December 15 the user approved candidate 3 for replay diagnostics, 5 for advisory references, 6 for input comparison and 7 only for fixed regression fixtures. Preserve the existing prompt and fallback paths, the 1–2 observation pilot and the separate proposal for candidate 4. No live answer gate, external publication or deployment. Compare the implementation with the retained pilot outcomes and the existing KB regression suite.

### Rollout verification

The [offline replay helper](../../../general/scripts/agent_replay.py) compares aligned JSONL events by turn, step, tags and exit codes. It reports the first observed difference separately from nonzero exits in each trace. It emits positions and counts without exposing the original answers or commands. The [fixed plan mode](../../../general/skills/agent-learning/references/replay.md#fixed-completion-fixtures) checks one explicitly selected completion turn, order and full item text including conditions. Equivalent paraphrases can fail. The command is for controlled tests only. No live prompts, client logs or model calls are intercepted.

The [advisory checker](../../../general/scripts/kb_lint.py) uses the existing targeted Markdown handler and full closeout path, plus staged targets from the index. It inspects literal CLI options, local headings and top-level Python definitions in active general guides and skills. It does not import referenced scripts. Dynamic options and alternate Markdown forms still need human review. No new hook was needed.

The [retrieval benchmark](../../../general/scripts/kb_benchmark.py) reports input differences separately from regressions in the result. The first run against the November baseline flagged the changed search script and corpus, with 331 documents added and 90 modified. The benchmark reported no regressions. A second run against the first matched all 72 conditions excluding timing, with no manifest differences. Both runs preceded this closeout entry. Later document changes should appear in future comparisons.

Rechecked all six archived trace summaries against the pilot digests. Both fixed completion fixtures passed. The earlier omission and all 22 deliberate mutations failed as expected. All 13 reference fixtures matched, with six nonblocking warnings and seven clean controls. Median targeted end-to-end check time was 79 ms on those samples. The full script suite passed 266 tests. Forced agent lint checked 11 files without findings. The earlier trials and rollout checks do not prove a reduction in live errors.

### Current checkpoint

The approved local rollout of 3, 5, 6 and 7 is complete. Observation of 1 and 2 continues under the existing schedule. Their permanent use and the separate notification pilot for candidate 4 remain pending in the [central backlog](../../../TODO.md#knowledge-base). No background jobs or publication steps remain for this rollout.

## Candidate 4 observation pilot

The user authorized the previously proposed grouping pilot, including observation only. The existing Codex handlers and the shell fallback already deliver review notices. Preserve every message, order, exit code, decision, confirmation boundary and review receipt. Use only local reminder metadata. No external delivery, model, transcript mining, new hook or actual suppression.

Predeclared comparison: reproduce unchanged pending reminders with real local producers in a disposable fixture. An exact unchanged review identity repeated within five minutes of the first observation on the same local date, session and emitting channel is a candidate. Keep the first occurrence, stage changes, new evidence, changed periods, another session, expired windows and unknown identities separate. Protect failure and closeout warnings. Dated TODO reminders and permission requests are never candidates. A review that cleared and returned starts a new group. Require identical baseline and observed outputs, no false candidates on controls, no raw message or session identifiers, and an unavailable observer that cannot interrupt delivery. This measures service notices, not confirmed human interruptions.

### Notification pilot results

The [local observer](../../../general/scripts/notice_watch.py) counts daily metrics reminders, practice reminder bundles, prompt summaries and stop summaries separately. Existing producers cover both the Codex hook and shell fallback. The isolated Codex dispatcher loads its sibling by path. No new hook or service was installed. Monitoring never changes the notification, delivery timing policy, review receipts or the decision to block a stop.

The earlier maintenance test reproduced a due set on prompt and stop. The disposable comparison used the original and modified producers with the same pending daily, weekly and monthly items. Three prompt and stop pairs with independent practice preparation were followed by a changed set, a separate session, a cleared and reopened set, two protected source failures and two shell fallback calls. All 17 outputs matched across original, disabled and enabled runs after normalizing the disposable home path. All three output vectors had SHA-256 prefix `0b3378940990f75b`. The two pending files stayed unchanged.

The enabled replay counted 21 emitted bundles across the four channels. Ten were possible repeats: three daily, three practice, two prompt and two stop. Nine were first observations and two were protected. One prompt can produce more than one bundle. No conclusion about human interruption rates follows. The original, disabled and enabled fixture runs took 2.40, 2.18 and 2.44 seconds respectively. Process timings are noisy. A separate 100-call local counter check took 0.29 ms median per event. The full script suite passed 277 tests including the fixed window, date rollover, missing session, changed evidence, channel isolation, protected notices, damaged state, lock contention and stop blockers.

### Pilot checkpoint

Observation enabled on December 15 with zero live observations. The private 4 KiB `~/ai-data/agent-metrics/notice-watch.json` retains daily aggregates for 45 days of active observation and hashed group identities for a five-minute window, pruned on updates. The adjacent lock contains no data. No message bodies or transcripts are collected. Contention may drop a sample. Use [the local controls](../../../general/knowledge/knowledge-base/setup-another-pc.md#review-notice-observation) to inspect or pause. The monthly practice review due January 15, 2027, will assess actual evidence on the next active session. The [central backlog](../../../TODO.md#knowledge-base) retains the separate decisions for 1–2 and 4. No automatic grouping or suppression is approved.

## Changes

Added the local collector, monitor, opt-in observation pilot, tests and usage notes. Integrated normal sync, daily metrics and agent-learning. Updated this log and the central backlog. No external scheduler, plugin installation or automatic knowledge correction.

## Status and risks

December 15 update. [Weekly screening of all new versions](2026-12-15-agents-best-of-agent-harnesses.md#weekly-screening-of-all-new-versions) covers the full Agent Harnesses catalog, including On the radar. This brings the source count to 28. The earlier activation measurements below describe the initial 27-source configuration.

Stages 1–4 verified locally. No background work remains. The local state at `~/ai-data/practice-discovery/state.json` used 100 KiB after activation. Keep it while change tracking is needed. It retains a single current record per URL. Listing signatures can miss changes outside the observed metadata. Counts measure samples and do not establish exhaustive coverage or time savings.

## Portable lesson

Use a mix of problem-driven searches and open exploration. Deduplicate by source revision and by mechanism across sources. Keep one slot for unfamiliar practices and allow an empty report.

## Task metrics: agents-practice-discovery-20261215

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-practice-discovery-20261215",
  "created": "2026-12-15T02:07:28.289165+03:00",
  "first_result": "unknown",
  "final_result": "pass",
  "state": "closed",
  "kind": "research",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Candidate 4 offline pilot and opt-in observation active. 17 identical outputs, 10 potential repeats in 21 fixture notices, 277 tests passed. No suppression. Assess real samples in the monthly review.",
  "operations": {
    "agents-research-external-practices": "2026-12-15T02:07:28.289222+03:00"
  },
  "updated": "2026-12-15T04:09:06.420779+03:00"
}
```
