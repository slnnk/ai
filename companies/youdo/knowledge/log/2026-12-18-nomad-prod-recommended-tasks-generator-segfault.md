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

## Changes

Production investigation used read-only requests. Added this note, a cross-reference in the historical periodic-job map and a proposed follow-up in the central backlog.

## Status and risks

Some runs logged successful output writes before the process crashed. Store contents and consumer-side freshness were not verified. The native failure mechanism in Turi Create remains unresolved, including model, input and worker contributions. See the production Nomad section of [the central backlog](../../../../TODO.md#nomad-production--periodic-jobs).

## Portable lesson

None.
