---
system: nexus
status: verified
checked: 2026-12-23
tags: [usage, gitlab-ci]
---
# Nexus request usage and GitLab runners on December 23

## Task

Check Nexus CE usage, identify the largest consumers and test whether new GitLab runners explain the increase.

## Context

The [previous incident](2026-12-10-nexus-request-limit-93956044.md) reached the request limit on December 10. Times below are MSK.

## Actions

Read the [Nexus](../systems/nexus.md) Usage Center counters via `GET /service/rest/metrics/data` and compared consecutive hourly readings.

Counted repository requests in access logs, compared GitLab runner job intervals, read manager registration data and sampled job traces. GitLab collection covered 12 runner records with one stale runner skipped and no collector errors.

## Findings

At 12:15 on December 23, Nexus reported 89,597 of 100,000 requests over 24 hours, up from 77,555 through 83,438 over two updates. The blocked request counter was zero.

Components stood at 17,852 of 40,000. The 24-hour access log count for `/repository/*` at noon was 89,549, 48 below the hourly metric. The previous 24 hours had 31,476 requests. NuGet accounted for 54,787 of the 58,073 additional requests.

At 12:15:56 the rolling log estimate reached 93,361. NuGet accounted for 66,161 requests (58,431 from the Debian NuGet MSBuild client 6.11.2), Docker 19,691 (14,052 on Business image paths), npm 4,357, Maven 2,176 and raw 976.

Between 10:00 and 12:00 traffic rose from 547 on December 22 to 12,541 on December 23. NuGet contributed 9,439 additional requests, Docker 1,400, Maven 835, npm 274 and raw 46.

The GitLab manager for #126 (`k8s-selectel`) registered on December 21 at 19:50:53. On December 23 between 10:00 and 12:00 it ran 37 of 47 Business jobs. Business `build-business-api` jobs [3407814](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3407814) and [3407961](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3407961) logged 1,435 and 1,421 Nexus NuGet GETs, including 851 and 837 package downloads. Equivalent builds on #122 ([3405174](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3405174)) and #123 (3406147 and 3403532) logged zero such GETs. Both package and HTTP cache mounts were present in BuildKit. In separate unit test jobs 3407821 and 3407968 the GitLab cache extracted successfully.

Across consecutive 24-hour windows ending at noon on December 22 and 23, Business jobs on #126 rose from 85 to 259 while those on #122 and #123 combined fell from 217 to 28. Separately, NuGet 7.9.0 accounted for 6,115 requests across Windows, Linux and macOS, including 5,499 metadata registration requests.

All 58,431 MSBuild 6.11.2 requests returned HTTP 200 for JSON metadata under `/repository/nuget/v3/content/`. None matched workload manifests or package downloads. Jobs 3407814 and 3407961 each logged 584 metadata GETs against the public endpoint. Their package downloads did not appear under this user agent on the backend. Client totals cannot be added to server counts or taken as a direct share of the quota.

## Changes

Local knowledge base only.

## Status and risks

The [CI configuration for job 3407961](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/blob/906e2a956e526a41bf8e74a8947af3ed81a282ca/.gitlab-ci.yml#L381-430) starts a job-local Docker daemon on `/builds/ci-docker.sock` and runs `docker build` without external cache import. The cache expires with the job pod even on a reused node. The separate `buildkitd-0` in `admin@mks-infra` has a PVC at `/var/lib/buildkit` but this build does not use it. The exact share of anonymous traffic attributable to this runner remains uncertain.

## Portable lesson

none
