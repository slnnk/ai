---
system: ios-ci
status: verified
checked: 2026-12-15
tags: [gitlab, ruby, ios, ci]
---
# DevOps-944 native gem architecture in YouDoApp CI

## Task

Prepare a merge request for [DevOps-944](https://youtrack.youdo.com/youtrack/issue/DevOps-944) from and into `develop` in `team-youdo-ios/YouDoApp`. Limit edits to the common Ruby setup in `.gitlab-ci.yml`. The [isolated experiment](2026-11-09-ios-ci-job-3283802-ruby-prism-architecture.md#isolated-bundler-comparison-on-december-14) verified Prism 2.3.0 with and without the proposed flag on the runner.

## Context

The existing checkout `/home/slnnk/git/YouDoApp` was clean on `IOS-5054`. Fetched `origin/develop` at `605f044f4c1253872e43e24292834ae4bcbb5934`. No local or remote task branch or matching GitLab MR was found. The default MR template is blank. The project enables squash and source deletion by default.

## Findings

The initial proposed name `DevOps-944-fix-native-gem-architecture` followed the general convention. It would break the YouTrack lookup. The alternative first-stage proposal was `DevOps-944` from `origin/develop`, matching the local iOS exception. Fastlane takes the full source branch as the issue ID (`fastlane/Fastfile:39,829-864`). The first YouTrack read found no comments. Unit tests require a comment containing `К тестированию` before tests start. No issue edit or comment authorized.

## CI effects

A plain push to this branch does not match workflow rules. An MR into `develop` automatically schedules Unit tests and then Build beta ad-hoc. Build development is manual. Fastlane sends Mattermost notifications, can remove Xcode archives older than ten days, and attempts issue state changes. Successful tests allow beta distribution through Firebase to the YouDo group, symbol uploads to Crashlytics and AppMetrica, a beta tag push and further notifications. No automatic production release. The second install in `generate.sh` inherits an export from the common setup. Keep the existing cleaning and installation steps.

## Preparation and approval

The user explicitly approved the original source branch `DevOps-944-fix-native-gem-architecture` at `605f044f` and the single-file edit. They declined the shorter name and said running CI was optional. This decision applies to this MR only. No skip directive was added. Created the approved local branch from the verified base. The only diff adds six lines in `.rbenv.before_script` after selecting Ruby. It appends the tested flag to existing options on Intel Ruby for Darwin. No changes to the generator, Fastlane, other jobs or the working runner. The index was empty.

The first publication proposal uses the original source and `develop` target. Ready, assigned to the user, squash and source deletion on merge enabled. Commit `build native gems for x86_64 Ruby on macOS`. Title `DevOps-944 Build native gems for x86_64 Ruby on macOS`. Exact description:

```markdown
На macOS с Ruby для x86_64 задаём архитектуру при сборке нативных гемов. Настройка действует при установке зависимостей в CI и при повторном вызове Bundler из `generate.sh`.

[DevOps-944](https://youtrack.youdo.com/youtrack/issue/DevOps-944)
```

GitLab CI Lint reported no errors or warnings. The parsed YAML matched the base after removing the single inserted step. The script passed Bash syntax validation and five simulated cases covering Intel Darwin, ARM Darwin, Linux and existing flags. The exact YAML step produced `-arch x86_64` in child Ruby on the runner. The full pipeline was not run. The verified snapshot, body and proposal under `~/ai-data/gitlab-workflow/DevOps-944/YouDoApp/` use 16 KiB for the publication check.

## Status

The user approved publishing with the described CI effects. The pre-stage snapshot matched. The entire staged diff contained only the approved six-line insertion in `.gitlab-ci.yml`. SHA-256 of the Git binary diff before staging, staged and committed was `cb6f81cffff6a25f18ce6c38e672e505f52ee5283097dbd1b2097eea2bceb4d6`. Pushed [85a0eb85a6](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/commit/85a0eb85a6bde1ccf11e2cb1863122e989e9d793) on the approved branch. Created and verified [Ready MR !3298](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/merge_requests/3298). SHA, source, target, title, description, assignment, squash and deletion settings matched. The checkout is clean. No merge, auto-merge, manual CI action or direct YouTrack write. See [central backlog](../../../../TODO.md#ios-ci).

[Pipeline 145434](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/pipelines/145434) failed in [Unit tests 3378503](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/jobs/3378503#L179) on `idcn-10`. The new shell block ran, Bundler reported 121 gems and Fastlane reached `yt_validate_issue`, which raised `Задача не готова к тестированию` before the test suite. The trace does not expose the YouTrack HTTP response. Both build jobs were skipped. The pipeline did not demonstrate a fresh native compilation. The user made CI success optional for this MR.

## December 15 verification and YouTrack draft

GitLab showed MR !3298 merged into `develop` on December 14 at 17:58 MSK, merge commit `4b96f566057ead3f0e40d744358cf71993356438`. The current branch contains the export. [Subsequent unit tests](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/jobs/3378658#L127) on `idcn-10` ran the guard and both installs successfully. The fresh compilation evidence comes from the earlier isolated experiment. YouTrack had no comments. The user then approved this exact draft with `Опубликуй`. A second preflight found no comments. Published [comment 74-126124](https://youtrack.youdo.com/youtrack/issue/DevOps-944#focus=Comments-74-126124.0-0) once. A separate GET verified the issue ID, exact text and both GitLab links. No task status change.

```markdown
Настроил сборку нативных гемов под `x86_64` для Intel Ruby на macOS. [MR !3298](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/merge_requests/3298) уже в `develop`.

Проверил на раннере — Prism 2.3.0 собрался с нуля и загрузился без ошибок. [Unit tests с новой настройкой](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/jobs/3378658) прошли.
```

## Closure confirmed December 15

The user closed DevOps-944. A read-only YouTrack check confirmed `Fixed` and `isResolved=true`. No open follow-up remains for this task.

## Task metrics: DevOps-944

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "DevOps-944",
  "created": "2026-12-14T17:54:51.825514+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "code",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Ready MR !3298 published and verified with approved source, target and six-line diff. User accepted CI limitation. Unit tests stopped at YouTrack validation after bundle install.",
  "updated": "2026-12-14T17:58:14.490357+03:00"
}
```
