---
system: nomad-prod
status: verified
checked: 2026-12-18
tags: [nomad, incident, recommendations, turicreate]
---
# Production recommendation generator crashes in Turi Create

## Task

Investigate the production Nomad periodic job `recommended-tasks-generator` and the alert for `recommended-tasks-generator/periodic-1797625800`.

## Context

The production parent runs in datacenter `data`, namespace `default`, every ten minutes with `ProhibitOverlap=true`. Current parent version 18 was submitted at 23:18:04 MSK on December 18. It uses `ap-2344-retry-model-download` pinned to digest `sha256:78011400628457f4e4f71ba68a081326ac1b98cce8cb7ac010d64027c38679df`.

## Actions

Read Nomad parent status, job version history, child allocations and task events through the CLI and API. Read filtered stdout and stderr through the allocation log API. Queried production Loki for worker kernel and OOM messages and sampled the last allocation statistics. Nomad access uses `SELECTEL_PROD_NOMAD_TOKEN` from the company environment.

## Findings

- At 23:57:44 MSK on December 18, all 18 retained launches between 19:50 and 23:50 had failed on `msk3-hdp-worker01`. Each ended with Docker exit code `139`. Earlier run results were outside the retained set. The parent is enabled and scheduled. Overlap prevention suppresses otherwise due launches while a child is active.
- Alerted allocation `2c826a49-8112-0583-d81d-d176eb2e4273` started at 23:30:03 MSK. The first attempt logged a successful save for 40,714 users at 23:35:42 and exited `139` at 23:35:44. The second started at 23:36:58, logged a successful save for 40,704 users at 23:42:33 and exited `139` at 23:42:35. The third started at 23:43:50, failed inside recommendation generation and exited `139` at 23:46:55. Nomad reported `Exceeded allowed attempts 1 in interval 10m0s and mode is "fail"`. The alert ended around 23:54 while the alerted allocation remained failed.
- The 23:50 child allocation `584e590a-bc40-dfef-b524-12f6a8526157` exited `139` at 23:52:58, restarted at 23:54:14 and failed again at 23:57:18. Its Python fatal stack enters `turi_model.recommend` through `candidates_generator.py:103`. The alerted allocation also logged `Fatal Python error: Aborted`, `Fatal Python error: Segmentation fault`, and `ToolkitError: Check failed (/build/src/core/storage/sframe_data/sarray_v2_type_encoding.cpp:1001): false` on different attempts.
- The two one-off `ap-2421-recommendation-batches` launches at 21:10 and 23:10 also failed with exit `139`, after logging saves for 40,577 and 40,718 users. Segfaults were present in retained routine launches before both one-offs.
- Nomad events did not report OOM. The last 23:50 sample shows about 1.45 GB usage against 10,000 MB configured, with no recorded peak. Loki returned no matching worker OOM records in the checked interval and no worker kernel stream. This does not establish historical memory or host health.

## Memory limit and pressure follow-up (2026-12-19)

- Nomad retained parent versions 13–18 from 18:01:07 to 23:18:04 MSK on December 18. All six had `MemoryMB=10000`, `MemoryMaxMB=0` and no Docker memory hard limit override, including the two `ap-2421-recommendation-batches` one-offs in versions 15 and 17. All 19 retained child allocations from 19:50 through 00:00 also received the same settings. The 00:00 child was running at 00:01:01. Versions 0–12 were no longer available from the live version API.
- Read-only local Git history for `deployments/generator.nomad` shows `memory = 10000` for the main generator group at introduction in `af42914` on April 6, 2021. The last memory-line change on the checked-out ancestry, `013f488` on June 25, 2021, removed a separate ranker group with the same setting. The generator stayed at 10000 before and after that change and still does at local checkout `5899dd9e`. No remote refresh was needed for that local comparison. Source history does not prove deployment history before retained version 13.
- Production VictoriaMetrics cAdvisor history for 23:25–23:59 MSK included all five Docker attempts for the alert allocation and its 23:50 successor. The effective limit was 10,485,760,000 bytes (9.77 GiB). The alert allocation peaked at 3.47 GiB total and 2.86 GiB working set. Its successor peaked at 1.86 GiB total. Recorded `container_oom_events_total` and `container_memory_failcnt` stayed zero in every series at 15-second evaluation resolution. Brief unobserved spikes cannot be excluded from usage samples alone.
- The worker root cgroup peaked at 56.74 GiB total and 11.30 GiB working set on 125.55 GiB physical RAM. Root cgroup OOM events, memory fail count and swap usage stayed at zero. Independent Zabbix host history for `msk3-hdp-worker01.youdo.corp` (host 10424) had 34 one-minute samples with 109.82–112.79 GiB available RAM and swap 100 percent free. Loki had worker service logs but no worker kernel stream to confirm kernel events. The observed memory metrics do not support host RAM exhaustion or container memory-limit exhaustion during either allocation. The signal and crash stack cannot establish the native cause.

## Changes

Production investigation used read-only requests. Added this note, a cross-reference in the historical periodic-job map and a proposed follow-up in the central backlog.

## Status and risks

Some runs logged successful output writes before the process crashed. Store contents and consumer-side freshness were not verified. The native failure mechanism in Turi Create remains unresolved, including model, input and worker contributions. See the production Nomad section of [the central backlog](../../../../TODO.md#nomad-production--periodic-jobs).

On December 19, the user said they would share the diagnosis with colleagues, who will handle the follow-up. We closed our corresponding backlog proposal on that basis. Contact, production recovery and the underlying cause remain unverified.

## Portable lesson

None.
