---
system: agents
status: verified
checked: 2026-12-16
tags: [practice-discovery, weekly, decisions]
---
# Decisions on the second December 16 weekly practice review

## Task

Record the user's decisions on all twelve studies in the [second December 16 weekly
practice review](2026-12-16-agents-practice-review-weekly-early-2.md#recommendations).
Apply the approved external-write recovery wording, measure shell startup locally,
and verify the existing Git publication checks against the approved patch.

## Context

The monitor held twelve pending decisions for report `2026-12-16-2`. This batch is
independent of the first December 16 report. The approved scope covers local work.

## Actions

Read the shared external-change and resumption rules, the GitLab publication procedure
and snapshot helper, and the monitor's decision and deferral handling. Measure five
command variants in one local session. Record report decisions using the full report
ID and keep the four deferred studies on the existing backlog entry.

## Findings

| Study | Decision | Scope or condition |
| --- | --- | --- |
| 1. `4a5be2f3c674` Connector authentication blocker | Deferred | Revisit after a comparable local stall. |
| 2. `0e8b05917b37` Action delivery states | Accepted and implemented | Documented recovery for uncertain external writes in the shared rules. |
| 3. `b97b18ee4d99` Cell-level terminal test | Deferred | Revisit after a rendering or input defect escapes current assertions. |
| 4. `c9c6f972a2b1` PS-Harness adoption | Rejected | Existing comparisons cover baseline and regression checks. |
| 5. `6c6bd28e8c22` Shell setup timing | Accepted and implemented | Completed the one-off local measurement below. |
| 6. `13abfa0ee516` Emulate event retries | Deferred | Revisit for a supported integration with an untested deduplication contract. |
| 7. `00b8d2411d45` Separate agent-file audit | Rejected | Existing reviews cover the useful distinctions. |
| 8. `65652b27cc38` Autobot procedure | Rejected | Keep the distinction between update, save and rendered readback when relevant. |
| 9. `c2ddd1ff7991` Check differences by content | Accepted and implemented | Reviewed the existing Git checks against the same-count substitution case. |
| 10. `ab7e892e5938` Open Artifacts installation | Rejected | Keep anchored feedback in existing comment channels. |
| 11. `aa71383faa45` Sandbox Credential Binding | Deferred | Revisit when an approved hosted guest has a concrete need for scoped egress authentication. |
| 12. `566baa8a7997` YYLO Benchmark installation | Rejected | Existing receipts and tests cover process and output evidence. |

### External-write recovery

The GitLab procedure already requires read-only reconciliation after a timed-out
change. The shared [external changes rule](../../../general/knowledge/README.md#external-changes)
previously described approval scope, while the resumption rule required rechecking live
state without making the retry decision explicit.

Dry walkthroughs covered a timed-out write found by its operation or resource ID,
an inconclusive lookup after a timeout, and a definite refusal. The first ends without
a repeat. The second stops and reports the unknown outcome. A documented refusal that
confirms no effect permits a retry only if the existing authorization covers it.
These walkthroughs made no external requests.

### Local shell startup

Python measured wall time with `perf_counter_ns` around `subprocess.run` under the same
working directory and environment. Each variant had one warm-up and 35 timed runs.
The order rotated each round. All runs returned 0 with empty stdout and stderr. The
95th percentile uses the nearest rank. The direct external command is the baseline
for the shell-wrapped external command.

| Invocation | Median, ms | P95, ms |
| --- | ---: | ---: |
| `/usr/bin/true` | 2.077 | 2.745 |
| `/bin/bash --noprofile --norc -c ':'` | 3.185 | 3.689 |
| `/bin/bash -lc ':'` | 8.142 | 9.289 |
| `/bin/bash --noprofile --norc -c '/usr/bin/true'` | 4.061 | 4.778 |
| `/bin/bash -lc '/usr/bin/true'` | 8.817 | 10.040 |

Login Bash added about 4.76 ms at the median relative to Bash without profiles for the
same external command in this session. The timings include subprocess execution and
output capture. They do not measure other hosts, shell configurations or entire tasks.

### Git publication checks

The [publication procedure](../../../current/skills/gitlab-workflow/references/publication.md#execute-the-approved-publication)
checks the pre-staging snapshot before staging. It then requires reviewing the whole
index and comparing the resulting commit with the approved task patch.
The [snapshot helper](../../../current/scripts/gitlab_repo.py) hashes the tracked and
staged diff bytes with SHA-256, so exchanging one difference for another before the
snapshot check changes the digest even when the change count stays the same. After
staging, the required review compares content. The helper does not automate that
post-staging comparison against approved hunks. The local review changed no Git state.

## Changes

Added retry guidance to the shared external changes section. This decision note
records the measurement and the Git check. The original report remains the source of
the recommendations.

## Status and risks

The [open backlog entry](../../../TODO.md#knowledge-base) retains four deferred
studies for monthly review. The decisions do not start a pilot or authorize a write
to an external system.

## Portable lesson

none

## Task metrics: agents-weekly-decisions-20261216-2

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-weekly-decisions-20261216-2",
  "created": "2026-12-16T01:11:51.983011+03:00",
  "first_result": "unknown",
  "final_result": "pass",
  "state": "closed",
  "kind": "review",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Verified all twelve saved decisions and four monthly deferrals. Covered the retry branches with dry walkthroughs, measured 35 runs per command and inspected existing Git publication checks locally.",
  "updated": "2026-12-16T01:13:12.986800+03:00",
  "operations": {
    "weekly-practice-decisions": "2026-12-16T01:13:12.986748+03:00"
  }
}
```
