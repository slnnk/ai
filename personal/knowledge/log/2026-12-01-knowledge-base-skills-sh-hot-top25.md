---
system: knowledge-base
status: verified
checked: 2026-12-01
tags: [agents, skills, research]
---
# Skills.sh Hot top 25 assessment

## Summary

The first 25 skills in the December 1 Hot snapshot do not justify adding a package, an orchestration service or a new general rule. Three practices fit existing work when it arises. Match final verification to the latest relevant change, check dynamic consumers before deleting code, and make operator actions explicit in release notes. The native context meter covers live Codex usage.

## Task

Assess ranks 1 through 25 of the [Skills.sh Hot leaderboard](https://www.skills.sh/hot) for agents using the local knowledge base.

## Context and actions

Used the raw page's ordered `initialSkills` data on 2026-12-01 instead of counting visible cards because the page collapses skills from the same source. The search crawler showed a different snapshot. The table records the directly fetched order and the Hot change values. Reviewed 25 upstream manifests, repository introductions and relevant supporting code or references. GitHub links are pinned to the retrieved tree revisions.

Compared with [Verifiable results](../../../general/knowledge/README.md#verifiable-results), [Affected flow](../../../general/knowledge/README.md#affected-flow), [Review evidence](../../../general/knowledge/README.md#review-evidence), [Task resumption](../../../general/knowledge/README.md#task-resumption) and the [ECC scope reconciliation](2026-11-12-agents-ecc-local-approaches.md#scope-reconciliation-november-14). The existing [peer leaderboard review](2026-12-01-knowledge-base-skills-leaderboard-assessment.md#candidate-changes-with-local-owners) already covers a fresh reader for consequential documents.

## Findings

| Rank | Skill | Hot change | Local decision |
| --- | --- | ---: | --- |
| 1 | [deepline-revenue-factory](https://code.deepline.com/.well-known/skills/deepline-revenue-factory/SKILL.md) | +20 | Skip. The paid GTM workflow checks source counts, records a baseline, schedules reviews and publishes through Deepline. Existing agent metrics already own the analogous evidence loop. |
| 2 | [coderabbit-review](https://github.com/coderabbitai/skills/blob/52ba2a6c12d765d2c9caecb468b53f7eac5c477a/skills/coderabbit-review/SKILL.md) | +7 | Skip. Local reviews use an authenticated CLI and hosted reviews use their own tools. Keep the existing source, reachable scenario and impact standard for findings. |
| 3 | [coderabbit-autofix](https://github.com/coderabbitai/skills/blob/52ba2a6c12d765d2c9caecb468b53f7eac5c477a/skills/coderabbit-autofix/SKILL.md) | +7 | Skip. Already validated feedback is independently checked before requested local fixes. The existing GitLab edit and publication approvals govern this step. |
| 4 | [gravitas](https://github.com/udaysharmadev/gravitas/blob/d282233136781ee1f200321d85892eadd5a4f8a3/skills/gravitas/SKILL.md) | +6 | Adapt when checking a consequential change. Pair each material criterion with a check run after the latest relevant change. The runtime binds validator receipts to snapshots, but the upstream host matrix offers no native Codex completion gate. |
| 5 | [gh-issue-sync](https://github.com/mitsuhiko/gh-issue-sync/blob/955fe4c48653599294f9130008a996e2d9048ef5/skill/SKILL.md) | +6 | Skip. Local Markdown issue copies support GitHub, including pushes that create or update issues and post queued comments. The local backlog and existing YouTrack process have different owners. |
| 6 | [agentix-ceo](https://github.com/agentix-cloud/skills/blob/9c768f4677a2907b36edce0e27073020ed9acf98/skills/agentix-ceo/SKILL.md) | +6 | Skip. Hosted or self-hosted team and worker orchestration adds a control plane and conflicts with the single-agent default. |
| 7 | [playwright-interactive](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/playwright-interactive/SKILL.md) | +6 | Defer to a UI task. Persistent browser and Electron handles suit repeated interactive QA. The manifest requires an unavailable js_repl tool in this session and specifies disabling sandboxing. |
| 8 | [coderabbit-secure](https://github.com/coderabbitai/skills/blob/52ba2a6c12d765d2c9caecb468b53f7eac5c477a/skills/coderabbit-secure/SKILL.md) | +4 | Skip. Hosted Deep Scan triage and scan management require a configured CodeRabbit service. No local instruction or KB gap was found. |
| 9 | [coderabbit-config](https://github.com/coderabbitai/skills/blob/52ba2a6c12d765d2c9caecb468b53f7eac5c477a/skills/coderabbit-config/SKILL.md) | +4 | Skip. Hosted MCP setup and local CLI configuration are distinct. Repository rules and settings matter only for a project that already uses CodeRabbit. |
| 10 | [playwright](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/playwright/SKILL.md) | +4 | Defer to a UI task. Terminal Playwright snapshots, refreshed element references and traces can support a browser task. The supplied wrapper uses npx and may fetch dependencies on demand. |
| 11 | [stack-diagram](https://github.com/caru-ini/stack-diagram/blob/1b375941783ff0b1503b91afa079cdf59a966523/skills/stack-diagram/SKILL.md) | +4 | Defer to a diagram task. Orthogonal topology diagrams support local HTML and PNG. Keep the local render and geometry review when a diagram is requested. Gallery sharing uses a separate upload script. |
| 12 | [context-budget](https://github.com/affaan-m/ecc/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/context-budget/SKILL.md) | +4 | Use the native meter when asked. Live Codex context comes from /status. A bounded installation audit estimates discovery overhead and answers a different question. Upstream tests check manifest wording. |
| 13 | [screenshot](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/screenshot/SKILL.md) | +4 | Defer to a desktop capture task. Operating-system screenshot fallback has separate prerequisites by platform. Relevant to explicit window or desktop capture. |
| 14 | [webly](https://github.com/webly-ai/webly-plugin/blob/3de288721f8ade98eb233f4406b28d5daba0a74e/skills/webly/SKILL.md) | +4 | Skip. Hosted sites and file sharing publish data externally. The host becomes relevant for a concrete publication request. |
| 15 | [anti-defensive-writing](https://github.com/zhuconv/viberesearch/blob/b21cb7d60d3805c079d99b9249b6c874242a2223/skills/writing/anti-defensive-writing/SKILL.md) | +4 | Skip. Removing defensive framing while preserving measured limits overlaps with the existing Humanizer pass. |
| 16 | [slidev-deck](https://github.com/zhuconv/viberesearch/blob/b21cb7d60d3805c079d99b9249b6c874242a2223/skills/visual/slidev-deck/SKILL.md) | +4 | Defer to a Slidev task. The repo-specific one-claim layout and rendered PDF page checks fit slide authoring when that format is requested. |
| 17 | [release-notes](https://github.com/zhuconv/viberesearch/blob/b21cb7d60d3805c079d99b9249b6c874242a2223/skills/writing/release-notes/SKILL.md) | +4 | Adapt when drafting release notes. Put operator actions first and verify who acts, what they do and how they confirm the upgrade. Apply to the existing release note draft, without adopting fixed word counts or an automatic reviewer. |
| 18 | [reclaim-code-entropy](https://github.com/zhuconv/viberesearch/blob/b21cb7d60d3805c079d99b9249b6c874242a2223/skills/code/reclaim-code-entropy/SKILL.md) | +4 | Adapt when reviewing a deletion. Check dynamic registrations, string keys, external consumers and compatibility before removing a candidate. Use Affected flow and the smallest check that would fail on a bad removal. |
| 19 | [readme-generator](https://github.com/zhuconv/viberesearch/blob/b21cb7d60d3805c079d99b9249b6c874242a2223/skills/writing/readme-generator/SKILL.md) | +4 | Defer to a repository README task. The outline and quick-start check help author a project README. Local KB templates already cover notes and maps. |
| 20 | [done](https://github.com/zhuconv/viberesearch/blob/b21cb7d60d3805c079d99b9249b6c874242a2223/skills/code/done/SKILL.md) | +4 | Skip. Closed PR status alone can trigger branch deletion. Local and remote branch cleanup each need their applicable authorization, and the workflow assumes GitHub worktrees. |
| 21 | [harness](https://github.com/tomgrv/devcontainer-features/blob/610858eaf116a419a558608390dc02736403088a/.agents/skills/harness/SKILL.md) | +4 | Skip. Feature and progress files duplicate the existing task record and sole backlog. Mandatory CI repair, commit and reviewer can expand the task. |
| 22 | [academic-humanizer](https://github.com/zhuconv/viberesearch/blob/b21cb7d60d3805c079d99b9249b6c874242a2223/skills/writing/academic-humanizer/SKILL.md) | +4 | Skip. Academic claim and citation discipline fits academic work. Local source evidence and the existing Humanizer pass cover the relevant technical prose. |
| 23 | [svg-to-png-render](https://github.com/zhuconv/viberesearch/blob/b21cb7d60d3805c079d99b9249b6c874242a2223/skills/visual/svg-to-png-render/SKILL.md) | +4 | Defer to an export task. Chromium rendering is relevant when an SVG must become a particular PNG size. |
| 24 | [untangle-codebase](https://github.com/caldoai/skills/blob/d5b68dace378219890d821adb3685538e2c69b04/skills/untangle-codebase/SKILL.md) | +3 | Skip. Whole-codebase refactoring and repeated delegation are too broad. For an approved narrow simplification, use the consumer evidence from rank 18. |
| 25 | [strategic-compact](https://github.com/affaan-m/ecc/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/strategic-compact/SKILL.md) | +3 | Skip. Phase-boundary checkpointing is already implemented. Upstream checks Claude Edit/Write events and transcript usage before prompting compaction. The declined resumption evaluation stays closed. |


For rank 4, the compatible local method is to tie a claimed result to a post-change check. If a final edit changes the output of the KB search helper, rerun the affected output fixture after that edit. This follows the existing verification rule. The upstream [host matrix and receipt design](https://github.com/udaysharmadev/gravitas/blob/d282233136781ee1f200321d85892eadd5a4f8a3/README.md#evidence-and-verification) describe stronger enforcement on other hosts. The source review does not establish a native Codex gate.

For rank 18, inspect dynamic imports, registry keys, scripts and external callers in a requested deletion review. The previous [retrieval stability change](2026-11-14-knowledge-base-rules-retrieval-stability.md) provides a local example of a fixed caller contract with fixtures for scope, ranking and pagination. If an old output path is proposed for removal, search for both option names and consumers of its output format. Preserve the surviving behavior in a fixture that exercises the actual entry point.

For rank 17, use the project release format. Put the reader's required action near the top and check instructions against the actual installer, migration or deployed version. For example, where upgrading changes a CLI option, name the affected versions, replacement option and observable verification. A separate reader run adds no new decision here beyond the earlier leaderboard assessment.

The [Deepline method](https://code.deepline.com/.well-known/skills/deepline-revenue-factory/references/defining-an-outcome.md) requires verified source counts before recurring tracking. The [GitHub sync implementation](https://github.com/mitsuhiko/gh-issue-sync/blob/955fe4c48653599294f9130008a996e2d9048ef5/internal/app/push.go) creates GitHub objects and handles queued comments after the preview branch. The [diagram gallery script](https://github.com/caru-ini/stack-diagram/blob/1b37594178/skills/stack-diagram/scripts/share.py) confirms an external publication path. The [Codex CLI reference](https://learn.chatgpt.com/docs/developer-commands?surface=cli) and [app command reference](https://learn.chatgpt.com/docs/reference/commands) document the native status surface.

## Changes

Recorded this assessment in the personal knowledge log and refreshed the index.

## Status and risks

Assessment complete. The operational notes above are use-case advice within existing procedures. No new backlog item or standalone pilot is recommended. Runtime improvement has not been measured. No upstream code was executed, no investigated skill was installed, and no background research remains.

## Task metrics: 2026-12-01-skills-sh-hot-top25

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-01-skills-sh-hot-top25",
  "created": "2026-12-01T23:34:52.247286+03:00",
  "first_result": "unknown",
  "final_result": "pass",
  "state": "closed",
  "kind": "research",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Ranked page data checked against 25 upstream manifests; assessments and scope limits are in Findings.",
  "updated": "2026-12-01T23:34:52.247333+03:00"
}
```
