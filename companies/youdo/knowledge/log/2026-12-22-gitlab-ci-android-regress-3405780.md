---
system: gitlab-ci
status: verified
checked: 2026-12-22
tags: [android, gradle, runner]
---
# Android regress job 3405780 exhausted the Java heap

## Task

Explain why [regress 3405780](https://gitlab.youdo.sg/team-youdo-android/android-youdo4/-/jobs/3405780) took 211 minutes against the reported 90-minute baseline.

## Context

[Android CI](../systems/android-farm/ci-cd.md), project 79, staging pipeline 146649, commit `03707e38`, Docker runner 116.

## Actions

Compared GitLab traces and local Git revisions after fetch. Checked runner journal upload offsets against trace bytes, kernel logs, Docker and Gradle settings over SSH.

## Findings

Successful jobs 3378443, 3360231, 3356295 and 3317476 took 93–94 minutes. The first five commands took 63m09s vs 65m48s in 3378443. The sixth, `:youdoapp:assembleReleaseRustore`, took 146m12s vs 15m49s. Three bundle commands never ran.

At 15:56:17 MSK the uploaded trace ended at byte count 4592189 after `:web-view-impl:lintVitalAnalyzeReleaseRustore`. Runner updates continued until output resumed at 18:00:27 with `java.lang.OutOfMemoryError: Java heap space`. Five lint tasks and R8 failed. No competing job or kernel OOM kill appeared in the runner journal. Historical RAM and GC counters were unavailable. GC pressure is plausible but unverified.

Compared with `95ac6c092d`, `33b1307d06` (AND-4714) migrated KAPT to KSP and enabled Gradle caching. The failing command restored 1999 tasks vs zero. The image tag, CI YAML, 16 GiB heap and parallel setting matched. The trigger remains unproven.

## Changes

KB only. No retry or configuration change initiated.

## Status and risks

Diagnosis completed on 2026-12-22. A separate retry 3406865 was running at observation time. No remediation requested.

## User retry 3406865

On 2026-12-22 the user retried the same SHA. The scheduled check paused because its environment lacked GitLab access. Direct observation confirmed the sixth command began around 19:50:55 MSK and exceeded 20 minutes. The user was alerted. At 20:12 MSK the trace still advanced slowly through lint without an OOM. Read-only HotSpot performance counters from the Gradle daemon with `-Xmx16g` recorded three full collections totaling 26.84 s over 30.10 s. Old generation usage went from 17142634080 to 17163200528 bytes. This confirms severe GC pressure on the retry. It does not isolate a code change or establish the final outcome.

## Portable lesson

none

## Cancellation and MR preparation

The user requested cancellation and MR preparation and confirmed `Да, отменить #3406865`. GitLab returned `canceled` at 20:18:46 MSK and the runner reported zero builds. No retry requested.

In `team-youdo-android/android-youdo4`, new branch `raise-regress-heap-3406865` from `origin/develop` at `9293bef163` targets `develop`. No dedicated YouTrack issue found. The proposal references the affected job. Commit subject `raise gradle heap limit for regress builds`, Ready MR title `Raise Gradle heap limit for regress builds`. The original description and diff fingerprint are stored in `~/ai-data/gitlab-workflow/job-3406865/android-youdo4/` (16 KiB for publication verification).

One added sed command in the regress script changes Gradle Xmx from 16g to 20g, leaving Xms and Kotlin unchanged. Git diff check, isolated replacement test including repeated application and GitLab CI lint simulation for staging passed. The MR triggers feature, BrowserStack upload and notifications. Only staging exercises regress. Runtime outcome unknown. Publication approval requested, no staging, commit, push or MR yet.

## Revised scope on 2026-12-22

The user chose `В gradle.properties проекта для всех сборок, включая локальные`. This replaces the regress-only proposal and its approval request. The original script was intended to isolate the change to CI. Project configuration applies directly to all builds without rewriting a file in CI. The branch and base remain unchanged. The only delta is `-Xmx16g` to `-Xmx20g` in `gradle.properties`. Byte comparison, clean index, unchanged CI YAML, diff check and snapshot verification passed. Build behavior remains unverified.

Revised commit `raise gradle heap limit to 20 GiB`, Ready MR title `Raise Gradle heap limit to 20 GiB`, description in `config-body.txt` with the original failing job link. Both proposals occupy 28 KiB for change and approval verification. The revised diff requires publication approval. No commit, push or MR yet.

## Publication result

The user answered `Да` to publishing the revised project configuration diff to develop. This supersedes both pending approval statuses. The snapshot matched and the entire staged diff contained only `gradle.properties` line 2. The committed tree matched the reviewed index. Commit `2e357acb023b23244da33d487a1483886c2feb1d` was pushed to `raise-regress-heap-3406865`. [MR 2948](https://gitlab.youdo.sg/team-youdo-android/android-youdo4/-/merge_requests/2948) was created Ready against `develop`. Verification confirmed the revised title and description, SHA and sole changed file. The checkout was clean. [Pipeline 146734](https://gitlab.youdo.sg/team-youdo-android/android-youdo4/-/pipelines/146734) was running. No merge or retry was requested. The staging regress result remains unknown.

## Staging handoff

The user merged MR 2948 and answered `Да` to creating `update-staging` → `staging` for the same reviewed change. Fetched both refs. The only difference was Gradle Xmx. No open staging MR or existing source branch was present. Created and pushed `update-staging` at existing develop SHA `d66e124d5c51a24760a909b1c52aaf822a1428ae` without a new commit. Diff check and proposal comparison passed. [MR 2949](https://gitlab.youdo.sg/team-youdo-android/android-youdo4/-/merge_requests/2949) titled `Update staging` was verified open, Ready and mergeable. Its description links MR 2948 and the remote diff contains only the approved line. No MR pipeline was created. Staging regress is triggered on merge. Merge was outside the request. Proposal records now total 40 KiB for verification.

## Staging verification completed

[Regress 3406931](https://gitlab.youdo.sg/team-youdo-android/android-youdo4/-/jobs/3406931) on staging SHA `d9b6a4a66f` in pipeline 146735 succeeded on runner 116 from 20:29:29 to 22:05:49 MSK on 2026-12-22 (96m21s rounded). All nine commands succeeded. The trace matched six APK and three AAB files and GitLab recorded a 440014342-byte artifact archive. This supersedes the earlier pending runtime result.

Process arguments confirmed `-Xms16g -Xmx20g`. RuStore release assembly took 20m14s and triggered the requested warning. Sampled heap usage fell from 19.95 to 17.31 GiB across a full GC. No Java heap failure occurred. This single successful run does not establish long-term headroom. Direct monitoring finished with the job.
