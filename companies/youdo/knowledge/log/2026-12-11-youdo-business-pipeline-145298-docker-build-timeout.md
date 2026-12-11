---
system: youdo-business
status: verified
checked: 2026-12-11
tags: [gitlab-ci, docker, buildkit]
---
# Business pipeline 145298 Docker build timeouts

## Summary

Business master [pipeline 145298](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/pipelines/145298) failed at 12:34:42 MSK. Two image builds started within three seconds on runner 123 and timed out after two hours. Both traces stopped after BuildKit exported and tagged the local image and before the first `docker push`.

## Evidence

- [build-mock-migrations 3371412](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3371412) and [build-business-internal-api 3371414](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3371414) failed with `job_execution_timeout`. Runner journal and GitLab API agree. Seven other build-stage jobs and the .NET tests succeeded. Downstream jobs were skipped.
- [build-automation-web 3371417](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3371417) started at the same time on runner 123 and completed both pushes. [build-migrations 3371558](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3371558) in a later pipeline reproduced the post-export symptom on runner 123. Read-only SSH on `gitlab-runner-docker-2` confirmed an active `docker build` process with two open Unix connections to the host `dockerd` 28.3.0 and zero bytes queued on those sockets.
- Both B2B hosts received HTTP 401 on the unauthenticated Nexus registry endpoint over HTTP, and the affected host received HTTP 200 on the writable endpoint. HTTPS port 443 refused connections on both hosts. The affected daemon has that registry configured as insecure and the successful sibling jobs pushed to the same registry. The HTTPS refusal does not establish a causal link to the build hang.

## Status

The observed stall is at Docker build completion after local image export. The exact Docker or BuildKit cause remains undetermined. Read-only inspection finished. No runner, Nexus, project or pipeline state was changed.

### User retries at 12:36 MSK

[build-mock-migrations 3371687](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3371687) succeeded on runner 122 in 29 seconds, including pushes to Nexus. [build-business-internal-api 3371686](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3371686) landed on runner 123 and reproduced the post-export stall. At 12:38:11 MSK the trace ended before `docker push`, and the active process in the job container was still `docker build`. The user initiated the retries. The pipeline was running at the check.

### Runner reboot at 12:39 MSK

The user rebooted runner host `172.28.0.172`. Both running stuck attempts, 3371686 and 3371558, ended with `runner_system_failure` at 12:39:41 MSK. SSH confirmed boot at 12:39:52 MSK, Docker and GitLab Runner services active, and GitLab reported runner 123 online with a 12:40:21 MSK contact after boot. The latest [Business internal API attempt 3371689](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3371689) started on runner 122 and was still running. No post-reboot build had run on runner 123 at the check, so Docker build recovery on that host was unverified.
