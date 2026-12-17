---
system: automation-services
status: verified
checked: 2026-12-17
tags: [nginx, aasa]
---
# DevOps-946 AASA unlimited package universal link

## Task

Prepare a merge request for [DevOps-946](https://youtrack.youdo.com/youtrack/issue/DevOps-946). YouTrack specifies adding `/package/unlimited/` between `/package/` and `/profile/wallet/`. The issue had no comments or attachments at inspection.

## Context and actions

In `sysadmins/automation-services`, the `youdo.com` nginx vhost serves both AASA URLs from the same file. The Ansible nginx role copies the directory with its `nginx-static` tag. The original and accepted first proposal used the existing checkout at `/home/slnnk/git/automation-services`, new branch `DevOps-946-update-aasa` and refreshed `origin/master` base `34530de9fe2b04110ec24d83dd869f8b63e5408e`. No competing branch or open MR was found. The user approved the branch and edit with `Да, создать ветку и внести правку`.

Created the branch with `git switch --no-track -c DevOps-946-update-aasa origin/master` and inserted one line in `roles/nginx/files/sync/.well-known/apple-app-site-association`. The JSON parsed, the path was unique and adjacent to the specified entries, and removing that entry restored the baseline JSON. The task diff contains one insertion. `git diff --check` passed and the index was empty. The unrelated `lb-certificate.yml` remained unstaged with its original SHA-256 checksum `f21ff1946f793a3b17010b207bd7ab107b6ab55ecae8789c96deb9be9b6a8cfc`.

## Publication proposal

The original and final proposal used commit `add unlimited package path to aasa` and Ready MR title `DevOps-946 add unlimited package path to AASA`, assigned to `a.solonenko`, source `DevOps-946-update-aasa`, target `master`. The published description matched the proposal:

```markdown
Добавил `/package/unlimited/` в список путей AASA для youdo.com.

https://youtrack.youdo.com/youtrack/issue/DevOps-946
```

The feature push and MR events are eligible for Code Review. The first push excludes Molecule. The MR pipeline can offer manual `molecule-nomad`. No deployment or release jobs are configured for this publication. Inspected the project CI and shared template on refreshed `origin/master` at `ae696fae`.

## Status and risks

The user approved the publication with `Да, опубликовать МР`. The snapshot matched before staging. The entire staged diff, committed diff and GitLab MR diff matched the reviewed one-line patch. Pushed commit `418d2203a727621ff614c71dbbe7290eabbcb93a` to the approved source branch. GitLab independently confirmed the exact SHA, source, target, title and description in [Ready MR !1423](https://gitlab.youdo.sg/sysadmins/automation-services/-/merge_requests/1423), assigned to `a.solonenko`, squash off, source deletion on merge enabled. The last read-back showed [MR pipeline 145950](https://gitlab.youdo.sg/sysadmins/automation-services/-/pipelines/145950) running, with Code Review running and `molecule-nomad` manual. The index is empty and the original unstaged certificate file retains its checksum. No merge or rollout had been performed by the agent at publication.

The publication artifacts under `~/ai-data/gitlab-workflow/DevOps-946/automation-services/` occupy 16 KiB and retain the approved snapshot and exact metadata for audit. The [system map](../systems/automation-services/prod-selectel-nginx.md#delivery-path) records the affected delivery path. Requested MR publication is complete. No open task-specific backlog entry remains.

## Production verification

GitLab reported MR !1423 merged into `master` on 2026-12-17 at 15:54:29 MSK as `d60efc4c7223fa74199aaa4bdaa8a25b6d512f8a`. MR pipeline 145950 subsequently reported success. The merged AASA file matched the reviewed source blob byte for byte.

Before rollout, both hardware balancers served the original file at both HTTPS paths. A read-only preflight confirmed that nginx served both paths from `/var/www/.well-known/apple-app-site-association`. The user subsequently reported applying the update with Ansible. That superseded the proposed manual procedure. The agent performed no host writes.

After the user-reported rollout, both `/apple-app-site-association` and `/.well-known/apple-app-site-association` returned HTTP 200 and `application/json` via public `youdo.com` and separately via local TLS on `msk3-balancer02.youdo.corp` and `msk3-balancer03.youdo.corp`. All six response bodies contained 1,433 bytes and shared the merged file's SHA-256 `ce78fdab9c394b3d2196974d3f1bb5812cc9ed969226662c90764b76d09248c8`. All parsed as JSON and contained `/package/unlimited/` exactly once between `/package/` and `/profile/wallet/`. No manual rollout is pending. The check covered the live AASA file and both serving paths.

## Task metrics: DevOps-946

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "DevOps-946",
  "created": "2026-12-17T15:51:17.855423+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "gitlab-mr",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": 0,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Verified MR !1423 and its exact published diff, metadata and commit. Both approvals respected and original certificate edit preserved.",
  "updated": "2026-12-17T15:52:28.483939+03:00",
  "operations": {
    "automation-services-add-aasa-path": "2026-12-17T15:52:28.483896+03:00"
  }
}
```
