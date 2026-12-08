---
system: automation-services
status: verified
checked: 2026-12-07
tags: [nginx, aasa]
---
# DevOps-935 AASA universal link

## Task

Append the exact `/pro` path to the AASA file for [DevOps-935](https://youtrack.youdo.com/youtrack/issue/DevOps-935). Previous implementation: DevOps-926.

## Actions and findings

The user confirmed the proposed branch and local edit with `Да`. Created `DevOps-935-update-aasa` from `origin/master` at `f7686b74` in the existing automation-services checkout. Appended one path in `roles/nginx/files/sync/.well-known/apple-app-site-association`. JSON parsing, path uniqueness, final position, equality to the original document after removing the path, and the task diff whitespace check passed. The unrelated unstaged certificate playbook diff retained its checksum.

## Publication proposal

Ready MR to `master`, assigned to `a.solonenko`. Commit: `update AASA paths`. Title: `DevOps-935 update AASA paths`. Proposed description:

В конец списка путей Universal Links в AASA добавлен `/pro`.

[DevOps-935](https://youtrack.youdo.com/youtrack/issue/DevOps-935)

The shared CI template enables Code Review for feature branch pushes and MR events. The initial branch push skips Molecule. The MR permits manual molecule-nomad. No deployment job. The user approved this publication proposal with `Да`. The snapshot matched before staging. The complete staged diff and resulting commit matched the reviewed patch. Published commit `e47d48da099bc4501385b8e288c49612321bcea4`. GitLab verified the source, target, SHA, title and body of [MR !1408](https://gitlab.youdo.sg/sysadmins/automation-services/-/merge_requests/1408), Ready and assigned as proposed. Pipeline 144916 was pending at verification. The publication scope is complete. Production rollout was outside this approval.

## Production and issue update

The operator reported applying the AASA update in production. On explicit approval, posted the agreed summary to DevOps-935 and verified comment 74-125922 by reading its text back.

The user closed DevOps-935 on 2026-12-07. YouTrack confirmed a populated resolved timestamp. No open task-specific backlog entry remained.
