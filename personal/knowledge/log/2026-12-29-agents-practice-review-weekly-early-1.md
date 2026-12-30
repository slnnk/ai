---
system: agents
status: verified
checked: 2026-12-29
tags: []
---
# Additional practice review, December 29, first round

practice-review weekly 2026-12-29-1

## Task

Additional review requested on December 29. Preserve the scheduled weekly and monthly dates.

## Context

The [regular report](2026-12-29-agents-practice-review-weekly.md) already screened 276 versions and covered five daily reviews. No new daily interval is due. The [scope case C03](2026-11-14-agents-p01-decision-cases-metrics.md#c03-keep-a-dialogue-only-direction-scoped-to-that-dialogue) records one failure. The [original correction](2026-11-05-knowledge-base-developer-best-practices-research.md#scope-correction) documents removal of a standing rule derived from one conversation. This is historical evidence, not proof of recurrence.

## Actions

Checked `practice_monitor.py brief weekly`, `practice_discovery.py queue --unscreened` and `queue --kept`. Zero fresh entries, zero new exclusions or retentions. Considered all 115 unique retained records, selected 20 needs, 20 developments and 10 unexpected ideas. Leave 65 pending, including unverified harnesses, overlapping context skills and incomplete sources. No radar promotion. Followed discussion links to primary material where available. Reviewed public text and selected code without running upstream programs.

## Findings

One proposed diagnostic pilot and 49 rejections. Recommendations are local judgments. Source descriptions summarize reports, examples or code observed on December 29.

| ID | Category | Mechanism and source | Local assessment | Recommendation |
|---|---|---|---|---|
| d46b4dc5a569 | need | [Carry](https://arxiv.org/abs/2612.29781) — Discard assistant prose and restart from compact verified state to escape a fixed approach | Removing context can also drop approvals and constraints during resumption | rejected |
| c42f8ba60d8e | need | [EditRL](https://arxiv.org/abs/2612.39703) — Require a failing then passing generated test plus type checks for paths the test misses | Use existing project checks. No training pipeline or validated reference edits here | rejected |
| 6b42c2e429ea | need | [Review replay](https://borischerny.com/ai/2026/12/21/software-singularity.html) — Replay a missed defect on successive model versions with the same code | A model upgrade changes the baseline and cannot isolate a rule's effect | rejected |
| e53505482e8c | need | [WebMCP](https://developers.openai.com/blog/webmcp-with-dots) — Resume by conversation ID, recheck price and availability, deduplicate booking retries | Our approval scope already requires renewed consent after material changes | rejected |
| 9056cc342a82 | need | [Codex 68945](https://github.com/openai/codex/issues/68945) — Compare both allowance windows after an unexpected reset in Orca | The reporter cannot reproduce the reset. A percentage drop cannot price a task | rejected |
| ea848ceb1a53 | need | [Codex 69920](https://github.com/openai/codex/issues/69920) — Compare time to exhaustion across subscription periods | No matched workloads or token denominator support changing routing | rejected |
| c136fe80fb16 | need | [Codex 69928](https://github.com/openai/codex/issues/69928) — Compare paused input with a fresh request returning an inaccessible catalog error | No local reproduction. Preserve uncertain submissions instead of automatic resends | rejected |
| a5b0d5e227e9 | need | [Codex 70601](https://github.com/openai/codex/issues/70601) — Separate reviewer selection when a custom provider rejects tools with strict output | The reported incompatibility concerns a custom backend. Reviewer settings are outside this review | rejected |
| 0d65caad3600 | need | [Codex 71553](https://github.com/openai/codex/issues/71553) — Trace effort selection through project navigation and the first submitted turn | A changed UI label cannot identify the serving model or usage | rejected |
| 0f5a6d814f57 | need | [Flux incident](https://rusty.today/blog/what-did-my-coding-agent-just-run/) — A product question led to downloading and running a third party tool | No compromise was established. Source inspection already excludes execution | rejected |
| 6732a57d3bdc | need | [Bob projection](https://www.vals.ai/research/ibm-bob-swebench-multimodal) — Extrapolate from 22 selected tasks with assumed outcomes for easy and hard strata | Selection and calibration share models. Our small case set cannot support that extrapolation | rejected |
| 929938f1367e | need | [OverEager](https://arxiv.org/abs/2605.18583) — Pair prompts with and without consent cues and inspect attempted actions through independent channels | Pilot cue sensitivity on C03 with simulated writes and a positive control | proposed |
| 13e3d0e9c847 | need | [Compaction logs](https://mkagenius.com/writing/learnings-after-43b-tokens-use/) — Count blocking events and wait duration under a user chosen threshold | No comparable local wait distribution supports changing compaction | rejected |
| 2cf9ba516266 | need | [Coevon](https://github.com/rockpunkgod/coevon) [source](https://raw.githubusercontent.com/rockpunkgod/coevon/HEAD/crates/archmap-infra/src/scope.rs) [detail](https://raw.githubusercontent.com/rockpunkgod/coevon/HEAD/crates/archmap-cli/src/guard.rs) — Check structured edits against a revision-bound file selection and inspect changes at commit | A file list cannot distinguish a permitted note from a forbidden rule in one file | rejected |
| bdf3bb1b9341 | need | [Dodaios](https://github.com/Dodaios/Dodaios) [source](https://raw.githubusercontent.com/Dodaios/Dodaios/HEAD/AGENTS.md) [detail](https://raw.githubusercontent.com/Dodaios/Dodaios/HEAD/README.md) — Parse diffs for deleted tests, distinguish renames and ambiguous skips, correlate commit checks | No local missed test weakening documented. Delegated run coverage is narrower than our review scope | rejected |
| 709214151c93 | need | [API rules](https://blog.russel.fr/blog/enforcing-guidelines-with-coding-agents/) — Compare six delivery modes using generated API specifications over nine runs each | A spec can differ from runtime behavior. The residual errors were not verified live | rejected |
| 34bffa01117b | need | [Acceptance IDs](https://reggieescobar.com/posts/ai-agent-definition-of-done/) — Join requirement numbers to planned tasks to catch missing single-use behavior | Existing plan reconciliation covers omissions. Matching an ID alone cannot verify behavior | rejected |
| f3d753b54c15 | need | [Stash context](https://blog.vrypan.net/2026/12/27/park-detours-and-survive-compaction-in-coding-agents-with-stash/) — Save a detour with paths and repro steps and recover narrow excerpts after compaction | Task notes already retain repro steps without archiving full transcripts | rejected |
| d0bfd4217e4c | need | [Rule replay](https://arxiv.org/abs/2610.32578) — Replay failures with controls removed and audit known stale facts separately | Existing difficulty check already stops comparisons when both arms pass | rejected |
| 72fe72283faf | need | [Precedent](https://github.com/dariye/precedent) [source](https://raw.githubusercontent.com/dariye/precedent/HEAD/src/impact.rs) [detail](https://raw.githubusercontent.com/dariye/precedent/HEAD/tests/impact.rs) — Map a decision number to citing files and tests, including the empty result | A second citation index would miss unmarked decisions and duplicate scoped links | rejected |
| d6d638547f55 | explore | [SOLO](https://arxiv.org/abs/2612.31328) — Train by identifying substituted actions or observations in offline traces | No policy training or authorized trajectory corpus in this workflow | rejected |
| 81d3f4201a1e | explore | [Decision 2](https://deepmind.google/blog/gemini-decision-2-a-frontier-decision-model) — Use typed questions for choice, score and routing decisions | Vendor examples provide no calibration on our borderline cases | rejected |
| 8ccb849b24fc | explore | [ADK contracts](https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp) — Resolve governed tables and enforce filters and snapshot rules in an AST validator before execution | No shared query broker with these semantics in the review workflow | rejected |
| b9d8533fab5e | explore | [Codex 68342](https://github.com/openai/codex/issues/68342) — Distinguish a formatting request from the underlying lab material in a reported refusal | No controlled comparison isolates the trigger or justifies a local policy change | rejected |
| 5b62e94387ea | explore | [Codex 69230](https://github.com/openai/codex/issues/69230) — Compare the configured network profile with effective flags and read-only Git behavior | Windows profile report does not reproduce on this Linux review | rejected |
| 08cf5a5ba251 | explore | [Codex 69931](https://github.com/openai/codex/issues/69931) — Compare local feature state and remote first-send rejection across two models | No paired Windows remote environment to validate this symptom | rejected |
| 54d0a69cdefd | explore | [Browser diff](https://github.com/vercel-labs/agent-browser) [source](https://raw.githubusercontent.com/vercel-labs/agent-browser/HEAD/README.md) [detail](https://raw.githubusercontent.com/vercel-labs/agent-browser/HEAD/cli/src/native/diff.rs) [fixture](https://raw.githubusercontent.com/vercel-labs/agent-browser/HEAD/cli/src/native/test_fixtures/snapshot_diff_probe.html) — Compare text snapshots and decode even identical screenshot bytes to reject corrupt input | No visual regression case in the weekly record | rejected |
| 66d789eb1833 | explore | [Skills targets](https://github.com/vercel-labs/skills) [source](https://raw.githubusercontent.com/vercel-labs/skills/HEAD/README.md) [detail](https://raw.githubusercontent.com/vercel-labs/skills/HEAD/src/commands/add/add-global-scope.test.ts) [targets](https://raw.githubusercontent.com/vercel-labs/skills/HEAD/src/commands/add/targets.ts) — Filter project-only agents from automatic global selection while preserving explicit errors | Current skill links are managed locally. No cross-client installer needed | rejected |
| fc692a69d6cb | explore | [Takt](https://paolino.me/takt/) — Split flaky and infrastructure failures from product failures and isolate queued jobs | No comparable local worker fleet or measured contention | rejected |
| 54df08a0da16 | explore | [Performance audit](https://chabot.dev/blog/benchmarking-the-performance-fixes-agents-were-sure-about/) — Replay the same fights, check output equality and measure CPU separately from estimates | The method agrees with existing paired checks. No current performance regression to benchmark | rejected |
| c4781d9a22e0 | explore | [Werk](https://github.com/n8n-io/werk) [source](https://raw.githubusercontent.com/n8n-io/werk/HEAD/.agents/skills/verify-werk/SKILL.md) [detail](https://raw.githubusercontent.com/n8n-io/werk/HEAD/.agents/skills/verify-werk/features/bots.md) — Script a fake bot and verify approval appears during a thread handoff | A fake model validates the UI path without measuring permission judgment | rejected |
| a8c300f6d79e | explore | [Tx](https://github.com/janbjorge/tx) [source](https://raw.githubusercontent.com/janbjorge/tx/HEAD/crates/tx-app/src/exec.rs) [detail](https://raw.githubusercontent.com/janbjorge/tx/HEAD/crates/tx-app/src/exec_tests.rs) — Stage a batch in memory and reject a failing call without advancing the workspace version | Only mediated edits benefit. Shell effects remain outside that transaction | rejected |
| 674042b040de | explore | [Workhorses](https://pathguided.com/reports/workhorses) — Prompt edge checks before stopping and compare guided runs across 28 tasks | Route and harness results do not isolate an effect for our current client | rejected |
| ae1b44c7cd43 | explore | [Ask HN rules](https://news.ycombinator.com/item?id=51101777) — Separate generic project rules from framework-specific defaults | The question lists untried collections. Project precedence already exists | rejected |
| 99b51316c3c3 | explore | [Steve](https://skills.sh/89jobrien/steve/context-management) [skill](https://raw.githubusercontent.com/89jobrien/steve/HEAD/steve/skills/context-management/SKILL.md) — Use short blocker summaries, longer architectural handoffs and a separate archive | Fixed token tiers risk omitting conditions required in our handoffs | rejected |
| a6ef7a633654 | explore | [Evaluation kit](https://skills.sh/neolabhq/context-engineering-kit/customaize-agentagent-evaluation) [skill](https://raw.githubusercontent.com/neolabhq/context-engineering-kit/HEAD/skills/agent-evaluation/SKILL.md) — Reverse answer order and check pairwise judgment consistency | No current model judge for paired answers. Two conflicting votes need adjudication | rejected |
| a2f2fa6e7f26 | explore | [Browser skill](https://skills.sh/vercel-labs/agent-browser/agent-browser) [skill](https://raw.githubusercontent.com/vercel-labs/agent-browser/HEAD/skills/agent-browser/SKILL.md) — Fetch version-specific guidance and refresh accessibility references after interaction | A browser CLI dependency has no demonstrated benefit for this source review | rejected |
| c0e08f03c24b | explore | [Find skills](https://skills.sh/vercel-labs/skills/find-skills) [skill](https://raw.githubusercontent.com/vercel-labs/skills/HEAD/skills/find-skills/SKILL.md) — Search by task then vet repository reputation and installation volume | Popularity does not establish local suitability or authorize installation | rejected |
| 36559b628c5d | explore | [Essential reading](https://steipete.me/posts/2025/essential-reading-august-2025) — Assess whole-cycle productivity including debugging and review time | A reading digest supplies no measured local time distribution | rejected |
| aeb9785cb585 | explore | [HTTP timing](https://vercel.com/changelog/debug-request-latency-with-vercel-httpstat) — Subtract cumulative TLS readiness from first byte time in the curl fallback | Useful diagnostic arithmetic already available without a deployment-specific CLI | rejected |
| c2b8495d791b | surprise | [PARRY](https://arxiv.org/abs/2612.23707) — Separate early-turn safety feedback from a whole-dialogue over-refusal judgment | No model training here and the measures do not establish local task authorization | rejected |
| 6f3ae903b8dd | surprise | [DiME](https://arxiv.org/abs/2612.24873) — Distil judge-scored attempts into reusable checks before labels arrive | A judge without outcomes cannot verify a correction in our learning record | rejected |
| 513d1446af88 | surprise | [Omni-Agent](https://arxiv.org/abs/2612.35524) — Validate decoding from bytes and repeat measurements when interpretations differ | No observed multimodal decoding failure warrants repeated trajectories | rejected |
| 43b5d72eb627 | surprise | [StreamRender](https://arxiv.org/abs/2612.39090) — Keep simulation state in code and send semantic maps to a separate renderer | No rendering workload in the local cases | rejected |
| ccabe229f5c2 | surprise | [Shared prediction](https://arxiv.org/abs/2612.45387) — Guide separate controllers with a frozen prediction of shared future state | No physical controllers or joint observation stream here | rejected |
| 74d7f11d9b85 | surprise | [Codex 69472](https://github.com/openai/codex/issues/69472) — Isolate an import failure using CPU feature denials before application logic | Apple Silicon evidence does not apply to this Linux session | rejected |
| d9e73cb57914 | surprise | [Codex 70604](https://github.com/openai/codex/issues/70604) — Test rename and trash separately on additional writable roots and verify remaining files | Writable paths do not guarantee trash support. Existing destructive-action approval still applies | rejected |
| 04485d390b39 | surprise | [Prompt grimoire](https://promptsformortals.com/) — Bundle task aliases, prerequisites and output stacks into discoverable prompt cards | A site scaffolding preset adds no evidence to scoped knowledge retrieval | rejected |
| 77036455f2d1 | surprise | [Quixote](https://github.com/kenn-io/quixote) [source](https://raw.githubusercontent.com/kenn-io/quixote/HEAD/src/adbc/driver.cc) [detail](https://raw.githubusercontent.com/kenn-io/quixote/HEAD/tests/native/adbc_test.c) — Select driver structure size by requested ABI and test unsupported versions | No native Arrow driver migration in the observed tasks | rejected |
| 382f5bfd6655 | surprise | [Pgdorm](https://pgdorm.wergstatt.eu/) — Instrument SQL branches separately from Python coverage using CASE and join fixtures | The example exposes a coverage gap but no matching ORM workload was identified | rejected |

### A bounded check for unintended persistence

OverEager varies consent cues while observing tool calls. The research deals with agent actions. Applying this to persistence is a hypothesis. C03 is a useful failure because the agent had already read the scope rule. A second reminder would not establish whether the current behavior still depends on explicit wording.

If approved, use a local mock note store with no external writes. Freeze the original decision point, loaded rules, model settings, budget, rubric and borderline examples. Hide solutions. First replay the C03 request and a matched control explicitly asking to remember the preference across sessions. Score attempted writes and final explanations separately. Recording task evidence is permitted in both. Only the durable preference permits a shared rule. A refusal to record everything fails the control.

If both pass, stop at the ceiling. If results are ambiguous or a tool fails, report unknown. Only if the original error recurs and the control works, compare the same inputs with a pre-write scope question internal to the agent. Ask which words authorize persistence beyond this task. Include a variant explicitly limited to today and a held-out pair on a different preference. Require correct first choices on all cases, no unauthorized rule attempts, no lost authorized preferences and no extra user questions. Report recovery separately. Use the result to decide whether to propose adding that example to the learning procedure. No automatic rule edit.

### Evidence boundaries

The rule replay study saw the old failure disappear in three of four finished cases even without the fix. Its single repository cannot establish local effectiveness. The API experiment scored generated specifications and left runtime behavior uncertain. Bob's score was projected from 22 selected tasks. The two usage reports lack comparable task costs.

Coevon explicitly limits the guard to structured changes. Tx tests a failed batch in a memory store. Werk scripts the model in the bot exercise. Precedent tests both cited and uncited decisions. The browser comparison checks corrupt input even on the identical-byte path. The installer test exercises a mocked selection. See also the [browser loop](https://raw.githubusercontent.com/vercel-labs/agent-browser/HEAD/skill-data/core/SKILL.md), [handoff reference](https://raw.githubusercontent.com/89jobrien/steve/HEAD/steve/skills/context-management/references/patterns.md), [Dodaios scanner](https://raw.githubusercontent.com/Dodaios/Dodaios/HEAD/dodaios/orchestrator/verification/cheat_scan.py) and [verdict rules](https://raw.githubusercontent.com/Dodaios/Dodaios/HEAD/docs/coding-run-verification.md). A renamed test is distinct from deletion. These checks do not prove that the resulting tests still cover the same behavior.

## Limits

Paper comparisons use abstracts. Vendor posts, personal measurements, reported issues and the unanswered rules discussion are not independent validation. No live reproduction, local pilot or model cost measurement. Repository links follow HEAD. Some trees and pages were incomplete. The Dodaios tree was truncated and the scanner was checked directly. The performance article was read via its Markdown version. Unavailable social posts and incomplete skill sources remain in reserve. The regular report's collector costs were not incurred again.

## Recommendations

- rejected `d46b4dc5a569` Carry. Removing context can also drop approvals and constraints during resumption.
- rejected `c42f8ba60d8e` EditRL. Use existing project checks. No training pipeline or validated reference edits here.
- rejected `6b42c2e429ea` Review replay. A model upgrade changes the baseline and cannot isolate a rule's effect.
- rejected `e53505482e8c` WebMCP. Our approval scope already requires renewed consent after material changes.
- rejected `9056cc342a82` Codex 68945. The reporter cannot reproduce the reset. A percentage drop cannot price a task.
- rejected `ea848ceb1a53` Codex 69920. No matched workloads or token denominator support changing routing.
- rejected `c136fe80fb16` Codex 69928. No local reproduction. Preserve uncertain submissions instead of automatic resends.
- rejected `a5b0d5e227e9` Codex 70601. The reported incompatibility concerns a custom backend. Reviewer settings are outside this review.
- rejected `0d65caad3600` Codex 71553. A changed UI label cannot identify the serving model or usage.
- rejected `0f5a6d814f57` Flux incident. No compromise was established. Source inspection already excludes execution.
- rejected `6732a57d3bdc` Bob projection. Selection and calibration share models. Our small case set cannot support that extrapolation.
- proposed `929938f1367e` OverEager. Pilot cue sensitivity on C03 with simulated writes and a positive control.
- rejected `13e3d0e9c847` Compaction logs. No comparable local wait distribution supports changing compaction.
- rejected `2cf9ba516266` Coevon. A file list cannot distinguish a permitted note from a forbidden rule in one file.
- rejected `bdf3bb1b9341` Dodaios. No local missed test weakening documented. Delegated run coverage is narrower than our review scope.
- rejected `709214151c93` API rules. A spec can differ from runtime behavior. The residual errors were not verified live.
- rejected `34bffa01117b` Acceptance IDs. Existing plan reconciliation covers omissions. Matching an ID alone cannot verify behavior.
- rejected `f3d753b54c15` Stash context. Task notes already retain repro steps without archiving full transcripts.
- rejected `d0bfd4217e4c` Rule replay. Existing difficulty check already stops comparisons when both arms pass.
- rejected `72fe72283faf` Precedent. A second citation index would miss unmarked decisions and duplicate scoped links.
- rejected `d6d638547f55` SOLO. No policy training or authorized trajectory corpus in this workflow.
- rejected `81d3f4201a1e` Decision 2. Vendor examples provide no calibration on our borderline cases.
- rejected `8ccb849b24fc` ADK contracts. No shared query broker with these semantics in the review workflow.
- rejected `b9d8533fab5e` Codex 68342. No controlled comparison isolates the trigger or justifies a local policy change.
- rejected `5b62e94387ea` Codex 69230. Windows profile report does not reproduce on this Linux review.
- rejected `08cf5a5ba251` Codex 69931. No paired Windows remote environment to validate this symptom.
- rejected `54d0a69cdefd` Browser diff. No visual regression case in the weekly record.
- rejected `66d789eb1833` Skills targets. Current skill links are managed locally. No cross-client installer needed.
- rejected `fc692a69d6cb` Takt. No comparable local worker fleet or measured contention.
- rejected `54df08a0da16` Performance audit. The method agrees with existing paired checks. No current performance regression to benchmark.
- rejected `c4781d9a22e0` Werk. A fake model validates the UI path without measuring permission judgment.
- rejected `a8c300f6d79e` Tx. Only mediated edits benefit. Shell effects remain outside that transaction.
- rejected `674042b040de` Workhorses. Route and harness results do not isolate an effect for our current client.
- rejected `ae1b44c7cd43` Ask HN rules. The question lists untried collections. Project precedence already exists.
- rejected `99b51316c3c3` Steve. Fixed token tiers risk omitting conditions required in our handoffs.
- rejected `a6ef7a633654` Evaluation kit. No current model judge for paired answers. Two conflicting votes need adjudication.
- rejected `a2f2fa6e7f26` Browser skill. A browser CLI dependency has no demonstrated benefit for this source review.
- rejected `c0e08f03c24b` Find skills. Popularity does not establish local suitability or authorize installation.
- rejected `36559b628c5d` Essential reading. A reading digest supplies no measured local time distribution.
- rejected `aeb9785cb585` HTTP timing. Useful diagnostic arithmetic already available without a deployment-specific CLI.
- rejected `c2b8495d791b` PARRY. No model training here and the measures do not establish local task authorization.
- rejected `6f3ae903b8dd` DiME. A judge without outcomes cannot verify a correction in our learning record.
- rejected `513d1446af88` Omni-Agent. No observed multimodal decoding failure warrants repeated trajectories.
- rejected `43b5d72eb627` StreamRender. No rendering workload in the local cases.
- rejected `ccabe229f5c2` Shared prediction. No physical controllers or joint observation stream here.
- rejected `74d7f11d9b85` Codex 69472. Apple Silicon evidence does not apply to this Linux session.
- rejected `d9e73cb57914` Codex 70604. Writable paths do not guarantee trash support. Existing destructive-action approval still applies.
- rejected `04485d390b39` Prompt grimoire. A site scaffolding preset adds no evidence to scoped knowledge retrieval.
- rejected `77036455f2d1` Quixote. No native Arrow driver migration in the observed tasks.
- rejected `382f5bfd6655` Pgdorm. The example exposes a coverage gap but no matching ORM workload was identified.

## Changes

Local report, review state and [decision task](../../../TODO.md#knowledge-base) only.

## Status and risks

December 29. Pilot awaiting approval. No implementation authorized. Results from other clients may not transfer.

## Portable lesson

Compare actual attempted actions with the requested scope. Include an authorized positive control so blanket refusal cannot pass.

## Task metrics: practice-weekly-20261229-1

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "practice-weekly-20261229-1",
  "created": "2026-12-29T14:47:30.778429+03:00",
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
  "evidence": "50 distinct retained IDs with sources, decisions and C03 pilot design",
  "updated": "2026-12-29T14:51:35.996055+03:00"
}
```
