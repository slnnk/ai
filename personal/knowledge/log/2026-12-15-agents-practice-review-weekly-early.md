---
system: agents
status: verified
checked: 2026-12-15
tags: [practice-discovery, weekly, screening]
---
# Early weekly practice review and live queue screening

practice-review weekly 2026-12-15

## Task

The user explicitly confirmed an additional weekly review on December 15 against the live local queue. Keep the regular Monday review due December 21 and the monthly review due January 15. No adoption, installation, external publication or change to the recurring calendar was requested.

## Context

The [initial catalog import](2026-12-15-agents-best-of-agent-harnesses.md#weekly-screening-of-all-new-versions) linked 219 projects, including 35 radar candidates. One project overlapped another source. There were 382 unscreened versions, seven previously reviewed and no retained or skipped entries. The daily review was complete with no unresolved recurrence. The normal receipt covers 27 feeds. The catalog was initialized separately the same day. No additional feed scan was needed.

## Actions

Read the weekly brief, checked for an existing report and screened all 382 distinct IDs from `practice_discovery.py queue --unscreened`. Compared source titles, descriptions, URLs and prior decisions. Checked ambiguous listings and reused the [same-day README checks](2026-12-15-agents-best-of-agent-harnesses.md#on-the-radar) for all 35 matching radar repositories. Verified the three selected repository commits and followed the implementation paths below. The two Skills.sh evaluation pages that initially failed to resolve were reachable on the www host. Retained both until their contents can be compared.

The user requested an extra run before the first due date. Use the existing weekly completion routine with today's additional period in memory and the actual local date. Verify the decision partition, original reviews, next weekly and monthly dates and report digest before a single atomic save. No early calendar change is saved independently. The next reporting interval begins December 16.

The main proposal is to check whether the intended change actually reaches both sides of an experiment before spending model calls. This is a [proposal for a decision](../../../TODO.md#knowledge-base). The existing claim-check assessment can also use the stale-result case below. No new tool was installed.

## Findings

| Input | Retained | Excluded | Studied | Total |
|---|---:|---:|---:|---:|
| Repositories | 98 | 142 | 3 | 243 |
| Vendor publications | 15 | 45 | 2 | 62 |
| Skills | 19 | 5 | 0 | 24 |
| Independent blogs | 11 | 12 | 0 | 23 |
| Papers | 5 | 10 | 0 | 15 |
| Community | 5 | 10 | 0 | 15 |
| Total | 153 | 224 | 5 | 382 |

Within those totals, the catalog accounts for 87 retained, 129 excluded and three studied. Radar accounts for 12 retained, 20 excluded and the same three studies. Exclusions covered 48 client or platform mismatches, 67 unrelated subjects, 20 vendor-specific announcements and 89 alternative stacks or overlapping tools without a distinct current use. Examples include Windows-only client issues, vehicle physics, release announcements and full replacement orchestration stacks. Exclusion is scoped to the current revision.

Retained leads include [Context Mode](https://github.com/mksglu/context-mode) for searching command output, [Headroom](https://github.com/headroomlabs-ai/headroom) for log repetition, [GoodMemory](https://github.com/hjqcan/goodmemory) for traceable memory, [MCP Lens](https://github.com/labmimors/dsh-mcp-lens) for tool discovery and [YYLO Benchmark](https://github.com/yylo-dev/yylo-benchmark) for comparing agent runs. A retained entry can be selected in a later week without repeating its initial screening.

### Need 1. Avoid ineffective experiment comparisons

`e3132977b7b1` [Model Citizen](https://github.com/jakeselby/model-citizen). Before launching a pair, the [runner](https://github.com/JakeSelby/model-citizen/blob/53831eb6c83e93bd0ab4db274bf82cb3e07d5294/scripts/cost_bench.py#L1959-L1973) compares launch specifications and resolves profile fingerprints. [Pair checks](https://github.com/JakeSelby/model-citizen/blob/53831eb6c83e93bd0ab4db274bf82cb3e07d5294/scripts/replay_pair.py#L125-L160) reject unexpected differences and indistinguishable profiles. [Tests](https://github.com/JakeSelby/model-citizen/blob/53831eb6c83e93bd0ab4db274bf82cb3e07d5294/tests/test_replay_pair.py#L189-L247) cover refusal before launch.

In the [earlier comparison](2026-12-12-harness2-implementation-review.md#summary), 14 of 15 extra solver requests repeated the original prompt. Existing baseline checks address task difficulty. A separate offline check could compare effective inputs for a declared change, including the final prompt when that is the variable. Use the repeat case, a true single change, an unintended second difference and an explicitly planned repeat for variance. A useful check catches both invalid comparisons and allows both controls. Identical prompts alone do not invalidate comparisons of different models or tools.

### Need 2. Verify service recovery

`f97c52159d7d` [Production monitoring with Codex](https://developers.openai.com/blog/production-monitoring-with-codex). The workflow connects an alert to a time window, deployment history and competing explanations. After approved action it checks the original recovery signals. In the [December incident](../systems/trusttunnel-de.md#tls-transport-incident-2026-12-01), administrative access recovered while the public service still timed out. A useful handoff would name the user-visible signal and report its status separately. The existing incident evidence already captures the distinction. No extra production access is warranted.

### Exploration 1. Detect stale verification

`bf317c69fe1b` [Minimal Harness](https://github.com/denggui-ai/minimal-harness). [Completion](https://github.com/denggui-ai/minimal-harness/blob/665955c310bf2cd91712ef71ffb6b9b1e29d1131/template/.harness/harness.py#L1706-L1722) calls the audit before writing a successful status. [Freshness checks](https://github.com/denggui-ai/minimal-harness/blob/665955c310bf2cd91712ef71ffb6b9b1e29d1131/template/.harness/harness.py#L2090-L2117) bind the run to its contract, source snapshot and latest attempt. [Tests](https://github.com/denggui-ai/minimal-harness/blob/665955c310bf2cd91712ef71ffb6b9b1e29d1131/tests/test_harness.py#L867-L899) separate a code edit from generated bookkeeping. For the existing claim-check assessment, compare these two cases in Russian. The local verified-step helper already supports input digests. A second state store has no demonstrated benefit.

### Exploration 2. Explain replay failure

`2a03e6c1bf3c` [OrcaReplay](https://github.com/continuum-ai-corp/orcareplay). Its [replay command](https://github.com/Continuum-AI-Corp/OrcaReplay/blob/a9178ca26af95cfd3231b8eb2da4ae11dbbd0a84/packages/cli/src/commands/replay.ts#L745-L769) retains the agent exit code separately when a halted replay indicates failure. [Tests](https://github.com/Continuum-AI-Corp/OrcaReplay/blob/a9178ca26af95cfd3231b8eb2da4ae11dbbd0a84/packages/cli/test/replay-trace.test.ts#L79-L172) include clean traces and halt reasons. Our [offline comparison](../../../general/skills/agent-learning/references/replay.md#compare-actions) already identifies the first difference. A changed action alone cannot establish failure. Keep the local comparison and avoid capturing raw sessions.

### Cross-domain idea. Separate source validity from claim support

`3cf99729223b` [DeepMind citation checking](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity). The article distinguishes finding the referenced work from checking what evidence it contains. The latter can remain inconclusive. The catalog is a local example. Its repository description advertised 187 projects while the actual JSON contained 186 main entries including two archived, plus 35 radar candidates. A valid link cannot by itself justify a count. Keep the exact data source and counting rule with numerical findings.

## Limits

The first pass assessed relevance from available metadata and primary-source checks where needed. It was not a code audit of all 382 entries. The three repository studies were static. The two articles describe workflows and their outcomes were not independently reproduced. No trial, production access, new monitoring job or adoption was authorized. The pending queue after these decisions contains 153 retained versions. The 224 exclusions remain in local history, and the reviewed total rises from seven to twelve.

## Portable lesson

none

## Task metrics: agents-weekly-early-20261215

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-weekly-early-20261215",
  "created": "2026-12-15T04:46:11.437560+03:00",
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
  "evidence": "Verified all 382 decisions with the weekly completion routine, five selected sources and unchanged next dates. Live review receipt holds the final report digest.",
  "updated": "2026-12-15T04:49:36.410602+03:00",
  "operations": {
    "weekly-practice-review": "2026-12-15T04:49:36.410563+03:00"
  }
}
```
