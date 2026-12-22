---
system: lenochka
status: verified
checked: 2026-12-22
tags: [gitlab, incident]
---
# Release MR 10187 pipeline built the previous master commit

## Task

Independently verify the [Loop report](https://youdo.loop.ru/youdo/pl/dbbonoxest8uijitrzm5ikysqw) and suggest a remedy.

## Context

[GitLab](../systems/gitlab.md), project 18, [release MR !10187](https://gitlab.youdo.sg/youdo/youdo/-/merge_requests/10187), Lenochka Nomad allocation 348efbeb running release-1.0.32.

## Actions

Compared GitLab MR versions, commit parents, pipelines, job 3405755 trace and GitLab Rails API logs with Nomad and timestamped Docker logs. Checked deployed tag 0d8ea5d7 against the relevant local code.

## Findings

Moscow time. !10182 merged at 14:19:05.150. Freeze reached Lenochka at 14:19:13.373. It requested the MR pipeline at 14:19:14.180. GitLab finished the POST at 14:19:15.540 after 1.333 s. Version 227222 appeared at 14:19:14.550 on a0a89a70. Pipeline 146641 created at 14:19:14.938 used its first parent 3f827832 (version 227219). Exact internal SHA selection time unknown.

At 14:46:44 the production-target callback hit the missing head_pipeline guard in src/Managers/Manager.ts:523 and returned false. The publish job passed. At 15:19:40 a separate curl POST failed with HTTP 400 for lack of permission on master. No replacement was visible at last check.

## Changes

Read-only diagnosis. Knowledge records only.

## Status and risks

Do not promote 146641. The UI recreation path temporarily reopens master and lacks guaranteed restoration on exceptions (Manager.ts:169–184). Verify protection and replacement SHA before proceeding. [Proposal](../../../../TODO.md) pending a decision.

## Portable lesson

Check source tip against MR diff head before creation and validate the returned pipeline SHA and ID against the refreshed MR. Fail visibly on timeout or mismatch. Fixed delays cannot guarantee consistency.

## Follow-up on test0 and Site-26214

Pipeline 146699 checked out a0a89a70 including !10174. Publish returned true. The MR referenced the new pipeline and master protection was restored. The previous missing merge was !10182. The LoginHint failure on test0 has a separate cause.

On December 22 the [Nomad test](../systems/nomad-test.md) job youdo-test v57 had healthy allocations. MVC allocation 14f763b3 ran web/mvcapplication:146699. Static 146636 matched web !3683. Read-only Nomad allocation checks confirmed Staging, missing /app/appsettings.staging.json, only SberIdProfiles in appsettings.json, and no SberId settings in rendered local files, file.env, process environment or arguments. No values were retained. The startup readiness line was outside the retained Nomad log window.

At a0a89a70 .gitlab-ci.yml:143 copies MVC_STAGING_SETTINGS only for build_docker, not build_docker_release. SberIdConfiguration.cs:77 requires the SB environment selector. SberSignInFlow.cs:192 skips the Sber flow for an unconfigured client before checking the feature. A test-only runtime mount could supply sandbox settings without embedding credentials in the release image. No runtime changes or sign-in attempts made.
