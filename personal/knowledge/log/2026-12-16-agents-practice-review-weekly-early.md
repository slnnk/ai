---
system: agents
status: verified
checked: 2026-12-16
tags: [practice-discovery, weekly, screening]
---
# Early weekly review of agent practices for December 16

practice-review weekly 2026-12-16

## Task

The user requested an additional weekly practice review on December 16. Compare five studies with the current local workflow and preserve the regular Monday review on December 21 and the monthly review on January 15.

## Context

The [December 15 review](2026-12-15-agents-practice-review-weekly-early.md) already studied comparison preflight, service recovery, stale verification, replay failure and citation checking. The [December 16 daily review](2026-12-16-agents-daily-metrics-review.md) found two recurring operations already covered by shared helpers. Two separate test cases gave concrete needs for this review. A partial reminder snapshot omitted an optional field, and rollover fixtures gave different results around midnight in Moscow and UTC.

## Actions

Read the weekly brief and the 58 unscreened and 150 previously retained versions. Screened new versions using source metadata, existing local evidence, and primary sources for the selected studies. Considered the reserve without reclassifying it. Checked the five studies against existing fixtures and local rules. No discovery scan was repeated. The one available scan covered 28 sources without a recorded failure.

Use the existing weekly completion checks with an in-memory period for the additional review. Preserve both scheduled dates, the previous receipt and the deferred DeepMind item. Check that the added task, receipt digest and screening partition agree. The next reporting interval begins December 17.

## Findings

| New versions | Retained | Excluded | Studied | Total |
| --- | ---: | ---: | ---: | ---: |
| Papers | 2 | 12 | 2 | 16 |
| Repositories | 4 | 13 | 0 | 17 |
| Community | 7 | 8 | 1 | 16 |
| Vendor publications | 0 | 8 | 0 | 8 |
| Skills | 0 | 1 | 0 | 1 |
| Total | 13 | 42 | 3 | 58 |

Two studies came from outside the queue. Exclusions covered unrelated inference and media work, mismatched clients or environments, vendor release notices and overlapping stacks. The retained leads include AgentTax, the prompt experiment harness paper, Codex usage and resume reports, Open Artifacts, writing and skill tooling, and CI and metering studies. Retained leads have no adoption or execution decision. The screened reserve starts with 150 entries and gains 13.

### Need 1. Align the clock across test boundaries

`external-1` The [time-machine 3.6.0 documentation](https://time-machine.readthedocs.io/en/latest/usage.html) specifies that time mocking is confined to the current process or interpreter. [Python's subprocess documentation](https://docs.python.org/3/library/subprocess.html#subprocess.run) specifies that an explicit child environment replaces inheritance. Both mechanisms matter here. A fixed date in a parent fixture leaves production code in a subprocess on its own date unless the child gets the same clock and zone.

The local [practice monitor fixture](../../../general/scripts/tests/test_practice_monitor.py) replaced the monitor's calendar date while the scanner recorded the wall time. The unchanged baseline reproduced both rollover failures under the host timezone. The targeted monitor suite passed in UTC. The [notice fixture](../../../general/scripts/tests/test_codex_maintenance.py) passed under the host timezone and failed under UTC because the child environment omitted the timezone. Its test uses a stub for the practice monitor. A small fixture-only change could pass one explicit instant and zone across the points under test, then check both sides of local midnight under Moscow and UTC. Verify same-day reuse, one rollover and unchanged real clock behavior outside the fixtures. This calls for a targeted decision before editing the tests.

### Need 2. Read old serialized input before applying current defaults

`external-2` The [Kubernetes serialization compatibility procedure](https://raw.githubusercontent.com/kubernetes/kubernetes/master/staging/src/k8s.io/api/testdata/README.md) keeps old JSON, YAML and protobuf fixtures for released API versions. New readers decode and round-trip those historical samples. An intentional output change can have a separate expected result without rewriting the input sample. The [test entry point](https://raw.githubusercontent.com/kubernetes/kubernetes/master/staging/src/k8s.io/api/roundtrip_test.go) registers the schemes and runs compatibility checks.

Our [partial reminder snapshot](2026-12-15-agents-daily-instruction-review.md#findings) already exposed the missing field and led to a compatibility check on minimal input. No uncovered historical-reader gap was established. If a distinct previously generated shape bypasses today's controls, retain a sanitized example of that input and assert both the surviving reminder and the unknown coverage. There is no reason to create a general fixture archive for this case.

### Exploration 1. Measure retained evidence separately from the answer

`51fd6a5c8ad1` The [December 14 preprint](https://arxiv.org/html/2612.22551v1) scores which required evidence survives compression before checking the answer. It uses nine short tasks and eight public traces, with six predictions frozen before a second batch. At similar material budgets the location of relevant evidence affected retention, and eight trace summaries sometimes introduced identifiers absent from the source. Literal phrase matching is a deliberate metric with limited sensitivity to faithful paraphrase.

Our [24-turn completion case](2026-12-15-knowledge-base-codex-request-baseline.md#long-session) omitted all nine unresolved items before recovering all nine on request. The case had no observed compaction. The [existing completion fixtures](2026-12-15-agents-practice-discovery.md#rollout-verification) already check labels, order and conditions in replies. If an independently approved context comparison leaves the intermediate evidence unmeasured, predeclare a small evidence set with the remaining steps, their conditions and one decoy. Score what survives the supplied evidence separately from what reaches the answer. This distinguishes selection loss from failure to use evidence. It does not reopen the [declined resumption evaluation](2026-12-01-knowledge-base-skills-sh-hot-top25.md#findings).

### Exploration 2. Separate cumulative input from peak request size

`02b69884557b` The [Agent Token Traces repository](https://github.com/voracompute/agent-token-traces/tree/02077a4be986a4fbb35a7446dd6703e3ba6a8b39), committed December 14, publishes data from December 3 and 4. Its [accounting code](https://raw.githubusercontent.com/voracompute/agent-token-traces/02077a4be986a4fbb35a7446dd6703e3ba6a8b39/accounting.py) computes observed input plus output within each request and reports total volume separately. The optional cap metric replaces the actual output with the requested allowance. Unknown request usage invalidates total and peak metrics. An unknown cap affects cap metrics alone. The [offline tests](https://raw.githubusercontent.com/voracompute/agent-token-traces/02077a4be986a4fbb35a7446dd6703e3ba6a8b39/test_verify.py) check same-request peaks, missing counts, missing caps and independent hash and recalculation failures.

The [published method](https://github.com/voracompute/agent-token-traces/blob/main/METHOD.md) accounts for 1,137 requests from 144 runs, ten of which lack complete counts. The authors did not run a controlled context-limit comparison. Our [usage helper](../../../general/scripts/token_usage.py) summarizes session totals, and the daily note already keeps task attribution unknown. For an existing request-level investigation, name the denominator and compute a peak only when complete counts are already available. No increase in logging, retention or collection is warranted.

### Cross-domain idea. Measure what a second signal adds to existing checks

`fa992e31dfe2` The [December 14 SilentFail-Bench preprint](https://arxiv.org/html/2612.22849v1) tests panel disagreement on the candidates an existing scoring model actually selected, using executed tests for the outcome. Its registered estimator found no reliable incremental value over the selector on either benchmark. The largest pooled upper bound among the post-hoc pooled estimates was 0.12 AUROC, above the 0.05 threshold the authors considered useful. A stronger judge's score gained 0.17 pooled AUROC in exploratory analysis. This does not justify adopting a panel or assuming independent design review is ineffective.

Our [review evidence rules](../../../general/knowledge/README.md#review-evidence) already require checking reachable behavior and underlying evidence. If someone proposes an added signal later, compare it with the checks already in use on the same completed cases and known failures. This study's selector and coding benchmark do not match our process for independent architecture review.

## Recommendations

- proposed `external-1` Fixed test clock and timezone across processes. Align the date, record timestamps and subprocess timezone in the affected rollover fixtures only.
- rejected `external-2` Kubernetes-style historical fixture archive. The current minimal-snapshot test covers the observed compatibility bug.
- rejected `51fd6a5c8ad1` Standalone context-retention pilot. Use the separate evidence score only if it fills a measured gap in an independently approved comparison.
- rejected `02b69884557b` Expanded token collection. Distinguish cumulative input from same-request peaks using existing data when a task actually needs that comparison.
- rejected `fa992e31dfe2` Extra critic or disagreement gate. Existing executed checks remain the baseline and the study did not demonstrate a transferable incremental gain.

## Limits

The screening assessed relevance and selected source mechanisms. It did not audit every repository or reproduce the preprints. The token repository code and tests were read without running upstream code. The local timezone observations characterize the identified fixtures and do not establish production clock errors. The evidence-retention and reviewer results do not authorize a new experiment, rule or rollout.

## Changes

Saved this review through the weekly monitor. Follow-up decisions belong to its [backlog entry](../../../TODO.md#knowledge-base). The only new proposal is the test fixture correction.

## Portable lesson

none

## Task metrics: agents-weekly-early-20261216

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-weekly-early-20261216",
  "created": "2026-12-16T00:25:13.749018+03:00",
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
  "evidence": "Verified five source comparisons and all 58 screening IDs. Standard completion passed on a disposable copy with both calendar dates and the existing DeepMind deferral preserved.",
  "operations": {
    "weekly-practice-review": "2026-12-16T00:25:13.749076+03:00"
  },
  "updated": "2026-12-16T00:25:13.749085+03:00"
}
```
