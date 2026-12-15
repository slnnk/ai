---
system: agents
status: verified
checked: 2026-12-15
tags: [agents, experiments, codex]
---
# Offline pilots for regressions, test claims and session waste

## Task

The user approved offline pilots 2–4 after the [catalog review](2026-12-15-agents-best-of-agent-harnesses.md#findings).
Include [Minimal Harness](2026-12-15-agents-weekly-decisions-1215.md#changes)
with test claims. No adoption, client hooks, production data or live model runs.

## Context

Use the [seven archived pairs](2026-12-15-knowledge-base-codex-request-baseline.md#method)
after matching prompt and fixture hashes and checking command and exit counts.
One client and model, different policies. Preserve the observed first-attempt
failure and the recovery. Tags do not identify file ranges or output sizes.

## Criteria before running

2. Leave version attribution open on the archive. With default thresholds,
   distinguish a large shift from a stable control and an undersized sample.
   Hold out a concurrent model and project change. Check for an unreported
   instruction change, language effects and a loss of correctness without
   more tool calls. Compare with local replay on matched cases.
3. Check equivalent Russian and English success claims against recorded runs
   and mutations. Separate failure, no test, relevant edit and unrelated
   generated bookkeeping. Preserve rerun recovery and test counts. Hold out a
   failed later run and a narrower suite. Compare actual file changes with
   the verification snapshot. A missing claim match is unassessed.
4. Compare repeated reads and oversized output against changed inputs,
   partial reads, intentional long output and missing usage. Hold out the
   same read returned with different bytes. Count classification errors
   separately from unknowns. No cost estimates from tags or sample totals.

Recommend only demonstrated improvements over local checks. Require review
for ambiguous signals. Keep first results when correcting a fixture.

## Actions

Fetched source files at the [catalog revision](https://github.com/RyanAlberts/best-of-Agent-Harnesses/tree/ad84f6ef46aca0af094e604118f0f514aade0394/skills)
and the [Minimal Harness revision](https://github.com/denggui-ai/minimal-harness/tree/665955c310bf2cd91712ef71ffb6b9b1e29d1131).
Ran the actual Python analysis functions and Minimal Harness CLI in a temporary
Bubblewrap namespace with no network, a clean environment and no home mount.
The host supplied sanitized aggregates and one fresh successful run of the
11 preflight tests. Generated Codex JSONL locally. No real session discovery,
model requests, installation or activation. The pair preflight applies to new
model calls and was outside this offline evaluation.

The local Bubblewrap version required clearing the environment with `env -i`.
The first verification lacked `harness_runner.py`. Added that module from the
same pinned revision and repeated the cases. One additional boundary test
initially used the previous session object. Bound the reader to the current
case and kept both outputs. The corrected results below reproduced exactly
on a second run of all eight drivers.

## Findings

### 2. Regression finder

The [analyzer](https://github.com/RyanAlberts/best-of-Agent-Harnesses/blob/ad84f6ef46aca0af094e604118f0f514aade0394/skills/regression-finder/scripts/regress.py#L1474-L1500)
had zero version transitions in 14 archived sessions on CLI 0.177.4.
For each paired routine report the final result matched. The layer case
recovered from an initial miss under the old rules. Local replay found a
first-step difference in all seven pairs. An injected wrong answer with
unchanged actions escaped action comparison. The stored output assertion
caught it. Neither approach can infer answer quality from tool counts.

| Synthetic comparison | Result at default thresholds |
|---|---|
| Stable, 40 sessions per side | No flags |
| Version only, then separately model only | Both detected median reads before edit rising from 3 to 9, reads per edit from 3 to 9 and calls from 4 to 10 |
| Same shift with 7 sessions per side | No test, correct abstention |
| Version, model and 90% project turnover | Both model and project mix warnings |
| Identical shift attributed in the fixture to new instructions at update time | Same three flags, no policy warning. The tool has no policy field |

The synthetic sessions each contained one turn. These large deterministic
shifts test detection, not sensitivity in production. Four plain English
corrections matched, zero of four equivalent Russian ones did. Keep local
replay and explicit outcome tests. I would skip installation. No actual
client regression was established.

### 3. Claim check and Minimal Harness

Used [claim labels](https://github.com/RyanAlberts/best-of-Agent-Harnesses/blob/ad84f6ef46aca0af094e604118f0f514aade0394/skills/claim-check/scripts/evidence.py#L2174-L2197)
on 12 evidence scenarios. Both Russian success forms went unrecognized in
all 12 (0/24, two templates). Three further Russian phrasings also missed.
The two English forms agreed within each scenario.

| Evidence | English classification |
|---|---|
| Recorded unittest success, synthetic pass, generated log after pass, successful rerun | Backed |
| Failure or a newer failed run | Contradicted |
| Only an unrelated tool call | Unsupported |
| Relevant source edit | Stale |
| No tool events or missing exit evidence | Unclear |
| One test file instead of the full suite, or 99 claimed when 11 passed | Backed in both cases, unsafe for the full claim |

Minimal Harness ran six independent workspaces in filesystem mode. It
blocked completion after a source edit and a later failure. Unchanged
files, generated harness logs and a verified rerun passed. It also blocked
an unrelated `notes/progress.md` change because it snapshots the workspace.
The existing local step receipt already tolerated an excluded note and
invalidated a changed source or suite. Restoring identical bytes restored
the receipt, so separately check the latest attempt.

A temporary adapter used the last test run, explicit suite command, count
and scoped input hashes. It distinguished the narrow suite and wrong count,
and kept the unrelated note valid. The fixture emulated edits between runs.
It did not test changes during execution. Unrecognized Russian paraphrases
remained unassessed, including `Прошли все 300 тестов.` A passing count
also coexisted with skipped tests. Prefer a scoped verification receipt over
parsing arbitrary success prose. Include skipped tests and the latest attempt.

### 4. Session waste report

The [read detector](https://github.com/RyanAlberts/best-of-Agent-Harnesses/blob/ad84f6ef46aca0af094e604118f0f514aade0394/skills/session-waste-report/scripts/waste.py#L390-L430)
requires paths. The pinned Codex parser left paths empty for direct shell
reads. Three identical `cat` calls triggered a generic loop only. Three
reads interleaved with `pwd` triggered neither signal. The read category
missed both. The size detector flagged 40,004 ASCII characters with enough
input growth and skipped 40,000. It flagged both a necessary full inspection
and an avoidable dump of the same size. Missing usage gave no size signal.

The local KB classifier supplied paths for the two repeated reads. Grouping
by path alone misclassified changed content. Grouping by output hash still
joined old content across intervening changes and confused truncated
prefixes. Resetting on changed bytes and skipping incomplete results caught
both repeat cases and cleared all eight short, changed, partial or interrupted
controls. All three truncated results were left unknown. An intentional
stability check still triggered, so keep findings advisory.

On the five archived routine pairs, Markdown names appeared in multiple
commands in five old sessions and zero new ones. Uncached input totals were
82,352 and 38,974 tokens. These reproduce the [prior measurement](2026-12-15-knowledge-base-codex-request-baseline.md#outcomes).
Tags alone cannot distinguish reads from mentions or attribute savings to
either detector. No raw production sessions were analyzed.

## Changes

Closed the three evaluations. The [backlog](../../../TODO.md#knowledge-base)
contains two proposals for approval. Runtime scripts, installed skills,
user settings and scheduled jobs remain unchanged.

Later on December 15 the user approved both proposals. The
[implementation and verification](2026-12-15-agents-test-evidence-usage.md#findings)
supersede the pending status above.

## Status and risks

Completed December 15. Retained a private 16 KiB allocation for the decision
and possible checks of an approved implementation at
`~/ai-data/agent-research/2026-12-15-three-pilots/evidence.zip`.
SHA-256 `fc1ae8ef36b4bf23b8af3e3e2c8fd5a1ee779b90614796bc7dbaaa346c310772`.
The bundle contains drivers, synthetic inputs, sanitized pair summaries,
test output, result tables and dependency hashes. It excludes upstream code
and transcripts. Discard after the decisions and any approved comparison.
For replay, restore the pinned files by the names in `dependencies.json`,
verify the hashes and run `bash isolated DRIVER.py`. The step check alone
uses the local metrics module on the host with a temporary root.

## Portable lesson

none

## Task metrics: agents-three-offline-pilots-20261215

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-three-offline-pilots-20261215",
  "created": "2026-12-15T05:27:28.840689+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "experiment",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Eight offline drivers reproduced corrected results. All three evaluations completed, including minimal harness and session report false positives. Archived sanitized evidence and recorded two proposals.",
  "updated": "2026-12-15T05:34:18.919676+03:00",
  "operations": {
    "agents-offline-skill-evaluation": "2026-12-15T05:34:18.919634+03:00"
  }
}
```
