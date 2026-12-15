---
system: agents
status: verified
checked: 2026-12-15
tags: [codex, harnesses, metrics]
---
# Best of Agent Harnesses for Codex sessions

## Task

Assess the [catalog](https://github.com/RyanAlberts/best-of-Agent-Harnesses/tree/ad84f6ef46aca0af094e604118f0f514aade0394) shared for discussion.

## Context

The [P1.4 replay](2026-11-14-agents-p14-transfer-protocol.md#final-pilot-result-on-november-18) observed repeated reads without establishing which were unnecessary.

## Actions

Compared the README and generator with MCP ranking, two skill implementations and selected test cases. The trusted startup receipt covered sync. No upstream code ran and no session logs were inspected.

## Findings

Category tables sort by stars. The [MCP ranking](https://github.com/RyanAlberts/best-of-Agent-Harnesses/blob/ad84f6ef46aca0af094e604118f0f514aade0394/mcp/server.py#L108-L148) prioritizes curated matches and otherwise combines word overlap with stars. Neither measures task success.

[Regression finder](https://github.com/RyanAlberts/best-of-Agent-Harnesses/blob/ad84f6ef46aca0af094e604118f0f514aade0394/skills/regression-finder/scripts/regress.py#L1327-L1355) flags concurrent model and project changes. Reads before the first edit could help investigate a shift after an update. Counts alone cannot establish waste or causality.

[Claim check](https://github.com/RyanAlberts/best-of-Agent-Harnesses/blob/ad84f6ef46aca0af094e604118f0f514aade0394/skills/claim-check/scripts/evidence.py#L2153-L2172) can mark an earlier pass stale after a relevant edit. Its English claim patterns and the regression tool's English correction patterns miss plain Russian equivalents.

## Catalog coverage on December 15

The user asked whether to include the catalog in [practice discovery](2026-12-15-agents-practice-discovery.md#stage-4-activation). The GitHub description said 187. At the pinned revision the [JSON](https://github.com/RyanAlberts/best-of-Agent-Harnesses/blob/ad84f6ef46aca0af094e604118f0f514aade0394/harnesses.json) had 186 projects in 12 categories. The 184 distinct non-archived URLs exclude Roo Code and Flowise. The separate graveyard was excluded.

Compared the 497,984-byte listing in memory against 171 local records from 27 sources using [URL normalization](../../../general/scripts/practice_discovery.py#L78). Only DeepSeek Harness matched a repository URL. Google agents-cli was represented by a skill and Codex by issues. This leaves 183 new repository URLs, or 181 projects without either kind of match. This measures the cache only. It does not establish novelty to the user or coverage of project releases.

The [daily monitor](../../../general/scripts/practice_monitor.py#L55) passes eight to the [collector](../../../general/scripts/practice_discovery.py#L288). The first eight rows all belong to progressive disclosure. A complete URL import would raise pending records from 164 to 347 against a [weekly review ceiling of five](../../../general/skills/agent-learning/references/practice-reviews.md). The existing Codex prompt hook and sync fallback already invoke the monitor.

Recommendation for discussion only. Use one fixed listing, make the full non-archived inventory searchable by topic and compare stable repository IDs on refresh. Queue new arrivals after the initial snapshot, retaining overflow for subsequent batches. Ignore star and ordering changes. Track commits separately only for deliberately watched projects. No new hook is needed. No implementation or pilot was requested.

Two examples relevant to the earlier repeated reads observation are [context-mode](https://github.com/mksglu/context-mode/blob/610cb0cc6b76fb51f4ef68fb482e75a6d93a1580/src/core/tools/batch.ts#L245-L276), which supports searching a batch by its source label, and [Headroom](https://github.com/headroomlabs-ai/headroom/blob/ff663a156e5657d0885239fbb2edd9dca0111adc/crates/headroom-core/src/transforms/log_compressor.rs#L2333-L2357), whose tests distinguish repeated warnings from different messages. Static inspection only. Local savings are unknown.

## First review of the 12 categories

The user approved the integration and a first review, including On the radar. This supersedes the earlier discussion-only scope for the collector. The table covers the 184 non-archived projects by catalog metadata. The links distinguish code examples from project leads. No upstream tools or tests ran.

| Category | Count | Local relevance |
|---|---:|---|
| Progressive disclosure | 8 | [context-mode](https://github.com/mksglu/context-mode) makes a previous command batch searchable. Headroom addresses repetitive log lines. Both could help when the same output is read twice. |
| Coding agent products | 29 | [OpenHands](https://github.com/OpenHands/OpenHands) is relevant for isolated repository work. Replacing the Codex client has no demonstrated benefit here. |
| Coding configs and SDKs | 18 | [Ouroboros](https://github.com/Q00/ouroboros/blob/47811fa1ce45dea2c59c796d4d9394d58fdbf9da/src/ouroboros/orchestrator/evidence/acceptance_gate.py#L44-L78) separates process success from acceptance. Its environment-unverifiable branch illustrates why a skipped check needs an explicit status. |
| Personal runtimes | 14 | [OpenHarness](https://github.com/HKUDS/OpenHarness) offers continuity across long sessions. The existing resumption note already serves that need locally. |
| Frameworks | 25 | [LangGraph](https://github.com/langchain-ai/langgraph) checkpoints suit branching workflows. The discovery calendar already resumes from a small local receipt. |
| Multi-agent orchestration | 22 | [Orkas](https://github.com/Orkas-AI/Orkas) suggests turn budgets and idle detection. These ideas do not require changing the single-agent default. |
| Plugins, MCP and CLI | 19 | [CocoIndex Code](https://github.com/cocoindex-io/cocoindex-code/blob/a552c3975b6fe611b96f275959cf255320980f99/src/cocoindex_code/query.py#L16-L56) supports vector queries with language filtering. The useful case is an unknown symbol. Exact names already have working lookup tools. |
| Memory and state | 6 | [Graphiti](https://github.com/getzep/graphiti) highlights the importance of when a fact applied. Our dated decisions already retain superseded evidence. |
| Evaluation | 19 | [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) separates tasks from scorers. A fixed scorer could help compare runs when prompts change. |
| Observability | 4 | [Phoenix](https://github.com/Arize-ai/phoenix) offers local tracing. Collecting full traces would expand the data retained beyond current task metrics. |
| Research | 6 | [GPT Researcher](https://github.com/assafelovic/gpt-researcher) combines local and web sources. Our local evidence must remain outside public queries. |
| Libraries and SDKs | 14 | [Agent Sandbox](https://github.com/kubernetes-sigs/agent-sandbox) targets isolated Kubernetes workloads. The listing reader needs only public GETs. |

## On the radar

The user explicitly requested checking candidates before promotion. On December 15 the [listing](https://github.com/RyanAlberts/best-of-Agent-Harnesses#-on-the-radar) contained 35 candidates. Read all 35 public README files for initial screening. Three mechanisms received a closer static check against implementation and tests.

- [Minimal Harness](https://github.com/denggui-ai/minimal-harness/blob/665955c310bf2cd91712ef71ffb6b9b1e29d1131/template/.harness/harness.py#L2090-L2117) compares the acceptance contract and source snapshot with saved evidence. Its [tests](https://github.com/denggui-ai/minimal-harness/blob/665955c310bf2cd91712ef71ffb6b9b1e29d1131/tests/test_harness.py#L867-L899) distinguish a code edit from generated bookkeeping. This is relevant to the open claim-check assessment because it can invalidate evidence without parsing a Russian success message.
- [Model Citizen](https://github.com/JakeSelby/model-citizen/blob/53831eb6c83e93bd0ab4db274bf82cb3e07d5294/scripts/replay_pair.py#L125-L160) rejects a pair when more than the chosen variable differs or the profiles resolve identically. [Preflight tests](https://github.com/JakeSelby/model-citizen/blob/53831eb6c83e93bd0ab4db274bf82cb3e07d5294/tests/test_replay_pair.py#L189-L247) cover refusal before launch. The [Harness2 review](2026-12-12-harness2-implementation-review.md#summary) found repeated identical prompts. A configuration difference alone still cannot prove the final prompts differ.
- [OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay/blob/a9178ca26af95cfd3231b8eb2da4ae11dbbd0a84/packages/cli/src/commands/replay.ts#L615-L635) reports where a replay request stopped matching. Its [tests](https://github.com/Continuum-AI-Corp/OrcaReplay/blob/a9178ca26af95cfd3231b8eb2da4ae11dbbd0a84/packages/cli/test/replay-trace.test.ts#L79-L159) check trace ancestry and divergence events. A first divergence can explain a failed fixture without treating the whole task as a regression. Local usage would require decisions about recording and retention.

The other 32 had README-level screening only. These groups record the initial disposition, without declaring any repository safe or ineffective.

| Area | Candidates | Assessment |
|---|---|---|
| Memory | MIRIX, llm-wiki-cli, mcp-memory-server, GoodMemory | Source provenance is useful. Screen capture, a second memory store or hosted retrieval would change local data handling. |
| Tool discovery | dsh-mcp-lens, mcp-guardian | On-demand schemas overlap with current tool discovery. Local overhead is unmeasured. |
| Evaluation and learning | evolver, openevolve, reef, yylo-benchmark, red-team-blue-team-agent-fabric | A scored comparison needs an agreed outcome and comparable tasks. No training or traffic capture is part of discovery. |
| Rules and delivery | Autobot, loopgate_harness, house-party-protocol, workkit, laravel-ai-verify, Giovanni | Evidence checks overlap with local hooks. Some workflows assume a specific client, framework or issue tracker. |
| Runtimes and collaboration | agenticSeek, ZCode, agentscope-java, intentkit, vibesdk, eko, antigravity-sdk-python, 5dive, teamcopilot, nausicaa-harness, atlarix-releases, agentlink, wippaAGENT | These change the runtime or team workflow. The current intake problem needs neither. |
| Specialized actions | placecall, jet-browser | Calling businesses and operating a browser are outside this task. |

## Changes

Added `agent-harnesses` as source 28 in [practice discovery](../../../general/scripts/practice_discovery.py). One listing provides the searchable snapshot, including radar. [Monitor briefs](../../../general/scripts/practice_monitor.py) expose counts and freshness. The existing daily hook and fallback share the calendar. The [review procedure](../../../general/skills/agent-learning/references/practice-reviews.md) includes pre-promotion screening. See the [operator guide](../../../general/knowledge/knowledge-base/setup-another-pc.md#on-demand-practice-discovery) for commands.

Ran `python3 -B ~/ai/general/scripts/practice_discovery.py scan --source agent-harnesses`. One public request returned 497,984 bytes in 0.53 seconds. The 219 searchable entries did not change any of the 171 existing records, seven reviewed decisions or calendar receipts. A second live read in memory yielded the same inventory and no queue events. The local state at `~/ai-data/practice-discovery/state.json` occupies 200 KiB. Keep it while change tracking and search are in use. No copies of remote READMEs were saved there.

The discovery and monitor suites passed 32 tests and the notice watcher passed 10. Simulated arrivals, promotions, snapshot failures, limits, filtering and deduplication are covered. A future real promotion has not been observed. The date of the first weekly review remains December 21, 2026 on the next active session.

## Weekly screening of all new versions

The user approved full catalog intake and weekly screening of new material across all sources. This supersedes the earlier snapshot-only baseline and eight-item sampling for this catalog. Other feeds retain their existing limits. The [collector](../../../general/scripts/practice_discovery.py#L361) uses the complete listing already retrieved by one request. It also picks up the old snapshot and any buffered candidates on upgrade. The daily hook and fallback still share the same schedule. No new background job was added.

Ran `python3 -B ~/ai/general/scripts/practice_discovery.py import-catalog` offline under the existing state lock. It linked 219 projects, including 35 radar candidates. DeepSeek Harness already had a record, so 218 new URLs joined 164 pending entries. A second import linked zero and left the file byte-identical. All 171 original IDs, titles, version dates and decisions survived. The calendar and last network receipt stayed unchanged. The live state occupies 332 KiB for change detection, search and review continuity.

The [weekly procedure](../../../general/skills/agent-learning/references/practice-reviews.md) assigns relevance judgments to the reviewing agent. The [monitor](../../../general/scripts/practice_monitor.py#L155) validates complete coverage of the unscreened IDs before saving any decisions. Exclusions become `skip`, promising or uncertain entries stay `pending` with a screening date and in-depth selections become `reviewed`. New evidence reopens screening. Previously retained candidates can fill later review slots. The five-slot limit applies only to detailed research. A proposal requires user approval before adoption.

The December 21 brief showed 382 unscreened versions, including Minimal Harness, Model Citizen and OrcaReplay. All three are eligible for the first review. Screening does not guarantee a proposal. No live review was closed or candidate excluded. The first real review remains due on the first active session on or after December 21.

The 35 discovery and monitor tests and 10 notice tests passed. A temporary copy of the full queue with simulated dates and no network calls rejected a missing ID, accepted five selections, carried 98 synthetic keep decisions to the next week and allowed a later selection. The live file remained unchanged during this exercise. Simulated choices have no bearing on the relevance of the projects.

## Status and risks

The user later confirmed an [early live review on December 15](2026-12-15-agents-practice-review-weekly-early.md). This supersedes the earlier forecast of the first review. The live queue now has 153 retained versions after 224 exclusions and five studies, including all three selected radar projects. The state file occupies 336 KiB. December 21 is still the next scheduled review.

On December 15 the user requested separate [backlog entries](../../../TODO.md#knowledge-base) for `regression-finder`, `claim-check` and `session-waste-report`. The first two received a source review above. Only the catalog description was read for the third. Local suitability is open for all three. No pilot was requested.

Later on December 15 the user authorized [three offline pilots](2026-12-15-agents-three-offline-pilots.md#findings).
All three evaluations finished. The later results supersede the open assessment above.

## Portable lesson

none

## Task metrics: agents-best-of-harnesses-20261215

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-best-of-harnesses-20261215",
  "created": "2026-12-15T04:13:52.420037+03:00",
  "first_result": "pass",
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
  "evidence": "Weekly screening of all new versions. Verified 382 pending, seven reviewed, repeat import, two simulated weeks on a disposable copy and 45 local tests.",
  "operations": {
    "research-agent-practices": "2026-12-15T04:13:52.420090+03:00"
  },
  "updated": "2026-12-15T04:40:10.993873+03:00"
}
```
