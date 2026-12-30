---
system: agents
status: verified
checked: 2026-12-29
tags: []
---
# Weekly practice review for December 28

practice-review weekly 2026-12-28

## Task

Assess the December 22–29 discovery queue against the existing workflow.

## Context

Five daily reviews covered the interval. The December 25 wording case concerned judgment, while December 27 concerned a scoped revision. Neither establishes a recurring gap in the current controls. See the [previous review](2026-12-21-agents-practice-review-weekly.md#context) for evaluator checks.

## Actions

Used practice_monitor.py brief weekly and practice_discovery.py queue with both filters. Screened 276 distinct new versions and considered 27 retained leads. Selected 46 new and four retained. Kept 92 unresolved leads including scope guards, tracing and repository tools. Excluded 138 unrelated platform reports, model releases, specialist tasks and duplicates. Left 23 previous leads in place. No radar promotion.

## Findings

The evidence below describes author reports, product announcements and issue reports. Recommendations are my assessment for this cycle. No change warrants implementation. In particular, a canary cannot validate editorial judgment and a completion claim needs evidence independent of the claim.

| ID | Category | Source and mechanism | Local assessment | Decision |
|---|---|---|---|---|
| c810170c9ea2 | surprise | [ITDRBench](https://arxiv.org/abs/2612.18871) — Simulated incidents track both continued exports and service health after submission | A separate availability check matters, but the lab cannot validate our live rollback paths | Reject |
| c6b44ec36951 | surprise | [VideoAHE](https://arxiv.org/abs/2612.30523) — Build checks from video evidence before comparing component edits | No raw video evaluation workload to justify this pipeline | Reject |
| 75e7772b8698 | surprise | [CFD](https://arxiv.org/abs/2612.30539) — Compare numerical output bit for bit throughout a language port | No deterministic numerical port in the reviewed cases | Reject |
| f56344bdc3ae | explore | [SWE-Carve](https://arxiv.org/abs/2612.30583) — Remove dependencies that break passing tests while retaining the issue and environment | Artificial omissions would change our baseline difficulty | Reject |
| a56709b7bafb | need | [Canaries](https://arxiv.org/abs/2612.30697) — A planted instruction predicts missed commits better than judgment errors | A sentinel cannot establish prose quality in the December 25 review | Reject |
| fe2a49788fad | explore | [Swarms](https://arxiv.org/abs/2612.31265) — Compare shared workspaces and communication against reuse of the winning file | Parallel versions would conflict with scoped ownership and solo mode | Reject |
| f8607908bd13 | surprise | [Group dynamics](https://arxiv.org/abs/2612.32309) — Track convergence and divergence in group messages as a coordination signal | No stable population of concurrent agents here | Reject |
| 9e02641e0c59 | need | [Bias observers](https://arxiv.org/abs/2612.34280) — Compare self forecasts with cross-model predictions on held-out prompts | Self ratings add no demonstrated signal to evidence-based metrics | Reject |
| e0c4f2d72390 | surprise | [Observer collapse](https://arxiv.org/abs/2612.34295) — Compare behavior under changed cues with blinded forecasts | The cue study cannot replace checks on actual task output | Reject |
| 157148cc5ece | need | [RAVEN](https://arxiv.org/abs/2612.34761) — Navigate related files and retrieve patterns from past reviews | Existing scoped rules and affected-flow checks cover the sampled revisions | Reject |
| 6947a1ffe589 | surprise | [Commit study](https://arxiv.org/abs/2612.34896) — Infer harness use and work patterns from public commits | Missing attribution makes commit counts unreliable for our task denominator | Reject |
| 4b8cb1a917ac | explore | [Senior SWE](https://arxiv.org/abs/2612.35119) — Adapt executable tests to each solution and judge quality separately | Generated tests need an independent oracle before replacing fixed cases | Reject |
| 2c5fa2174b45 | need | [Split selection](https://arxiv.org/abs/2612.35155) — Choose winners on each half and score on the other before acceptance | No large independent pool of comparable local cases for this estimator | Reject |
| c554da535d2b | surprise | [Decision assistants](https://arxiv.org/abs/2612.37771) — Score predictions by what a reader can infer about later outcomes | No measured reader outcome for local approval choices | Reject |
| a2735da675a1 | surprise | [Recall](https://arxiv.org/abs/2612.38888) — Repeat individual fact probes through intermediate training checkpoints | Hosted agents expose no training checkpoints | Reject |
| 40b3a3d6eddd | explore | [RepoDiet](https://arxiv.org/abs/2612.39207) — Evaluate deletion scope against historical cleanups and regression tests | Local evidence cannot authorize deletion of externally consumed files | Reject |
| 4dce3b5252a9 | explore | [Vibe-It](https://arxiv.org/abs/2612.39567) — Replay operations exactly and preserve unmatched fragments as unattributed | Full edit journals add retention costs beyond task evidence | Reject |
| d9e29bde3b97 | need | [Session Master](https://arxiv.org/abs/2612.39690) — Append decisions and hold compaction until handover is current | Open-task pointers already exist and forced compaction cannot depend on this hook | Reject |
| 77e6f8de3b78 | need | [Surrogate evaluation](https://arxiv.org/abs/2612.39727) — Freeze task and timeout and isolate grader data across sessions | Existing paired preflight covers input identity and no surrogate task is pending | Reject |
| 43186fbc4a08 | need | [Site obligations](https://arxiv.org/abs/2612.40693) — Name untrusted inputs and valid behavior locally and allow abstention | A blanket advisor risks rejecting valid inputs without a matching review case | Reject |
| ba8c87d17b5e | explore | [BenchSage](https://arxiv.org/abs/2612.40707) — Separate plan review from executable validation of generated tasks | Existing missing-call replay tests the current evaluator without four roles | Reject |
| 0ef25c7fb990 | explore | [Repair attribution](https://arxiv.org/abs/2612.41014) — Compare alternative pairings with identical aggregate outcomes | A local before-after count cannot identify individual counterfactual losses | Reject |
| 6d19f8fa7261 | need | [Ephemeral scripts](https://arxiv.org/abs/2612.41217) — Compare executed temporary helpers with the submitted patch | A patch alone misses helper effects and cannot replace command approvals | Reject |
| ba715686e4af | surprise | [Reviewer bias](https://arxiv.org/abs/2612.41229) — Compare ratings of neutral and persuasive rewrites of the same manuscript | Manuscript scores do not establish better local prose | Reject |
| 20c7166a7e67 | need | [Changing requirements](https://arxiv.org/abs/2612.41291) — Replay only checks valid at each saved build after revisions | Existing plan reconciliation tracks superseded requirements | Reject |
| 937e8feb8dd1 | need | [Repair recovery](https://arxiv.org/abs/2612.41320) — Start from a patch that fixes the target and breaks prior behavior and test both | Affected-flow checks already require retaining working behavior | Reject |
| 43feca3d6e6d | explore | [Last-place memory](https://arxiv.org/abs/2612.41406) — Spend a bounded loss allowance on memory-assisted retries after failure | No calibrated local harm budget or hidden oracle | Reject |
| c57d74f74396 | explore | [RSIBench](https://arxiv.org/abs/2612.41450) — Use trajectories to revise a fixed-model harness and check unseen tasks | Local rule edits require decisions and lack an unseen comparison set | Reject |
| 14a5e00762ab | surprise | [Kernel migration](https://arxiv.org/abs/2612.44332) — Measure target-device correctness and speed alongside migration time | No corresponding accelerator migration | Reject |
| 5b3339c7a345 | need | [Completion claims](https://arxiv.org/abs/2612.44815) — Score the claim and patch separately against evidence | Current completion checks and recorded first and final results cover the observed failure | Reject |
| 730643683bb5 | explore | [Gzip proofs](https://arxiv.org/abs/2612.44904) — Bound the proof to compressor and decompressor and check validity and termination | No formal specification for the deployment flow and file handling lies outside the proof | Reject |
| f8f948855161 | explore | [SWE-Xplorer](https://arxiv.org/abs/2612.44936) — Merge identical code states during search and hold a patch tournament | Comparable states would miss external deployment effects | Reject |
| 35e8f19642a7 | explore | [Environment assessment](https://arxiv.org/abs/2612.44951) — Rate knowledge artifacts by whether tools can enforce them | A maturity score adds no case evidence beyond local checks | Reject |
| 2fe87dcdf077 | explore | [FastRSI](https://arxiv.org/abs/2612.45300) — Replace scheduler and graph state while retaining workers across trials | No local inference runtime to refresh | Reject |
| a94f9f59de84 | need | [Oversight](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents) — Combine action rules with model judgments before execution | Vendor results cannot establish local coverage or replace approval gates | Reject |
| d2dec447d92c | need | [Code Mode](https://github.com/openai/codex/issues/70162) — Handle direct strings separately from nested tool text blocks | Current tool descriptions expose the return types and this review read the results | Reject |
| bc1dc5222b5a | need | [Blocked goals](https://github.com/openai/codex/issues/70177) — Repeated wakeups reread an unchanged human approval state | Local permission gates already require stopping on human dependencies | Reject |
| 2ce85719d7fb | explore | [SSH chat](https://github.com/openai/codex/issues/70597) — Contrast a connected terminal with a minimal read-only remote chat | No matching remote client failure in the daily evidence | Reject |
| 2fc8b8ba2ff3 | need | [MCP schemas](https://github.com/openai/codex/issues/70598) — Compare schema sets across threads after ignoring ordering | Remote payload size does not measure our actual model input | Reject |
| d20713eea9b3 | need | [Clarification](https://github.com/openai/codex/issues/70602) — Compare unanswered question duration with recorded usage | One desktop report cannot establish local idle costs | Reject |
| fdbfdaf35076 | need | [Scope correction](https://github.com/openai/codex/issues/71240) — Trace a tool invocation after a user narrowed the conversation to a question | Discussion already grants no execution authority | Reject |
| dee20c8527d7 | explore | [Effort override](https://github.com/openai/codex/issues/71548) — Request a middle-turn override with a return to the prior effort | The current follow-up interface lacks that parameter | Reject |
| e0cc2e24eeea | need | [MCP size](https://vercel.com/changelog/mcp-observability-now-shows-response-sizes) — Group response bytes by tool to locate large replies | Provider bytes cannot fill missing token measurements | Reject |
| f20dc8659549 | explore | [Drains](https://vercel.com/changelog/monitor-delivery-health-for-vercel-drains) — Compute delivery health over a rolling day grouped by outcome | No matching drain and daily scans already list failed sources | Reject |
| 1753a7a21e28 | explore | [Investigations](https://vercel.com/changelog/updates-to-vercel-agent-investigations-in-observability-plus) — Gate automatic investigation by severity and project | No local Vercel alert trigger or authority for automatic changes | Reject |
| 57735817c354 | explore | [CI identity](https://vercel.com/changelog/vercel-ci-tasks-can-now-access-aws-google-cloud-and-azure-with-oidc) — Exchange task-scoped identity under branch and repository trust conditions | The provider-specific task tags have no local runner target | Reject |
| 209114a95eed | need | [FEAL](https://arxiv.org/abs/2612.25628) — Distinguish failed measurement from a genuine zero before interpreting results | Daily review already preserves unknown observations | Reject |
| b34a84e6d855 | explore | [Submodules](https://github.com/openai/codex/issues/69219) — Surface nested checkout state in worktree lifecycle operations | Worktrees require explicit requests and no nested checkout case occurred | Reject |
| c715d9f7a2d2 | need | [Chat limit](https://github.com/openai/codex/issues/69229) — A forced thread restart loses continuity according to the reporter | No reproducible threshold and local task pointers already support resumption | Reject |
| f92362c21ca0 | explore | [Audio context](https://github.com/openai/codex/issues/69476) — Request removal of reviewed audio while preserving text history | No retained audio workload or supported selective removal | Reject |

## Recommendations

- rejected `c810170c9ea2` ITDRBench. A separate availability check matters, but the lab cannot validate our live rollback paths.
- rejected `c6b44ec36951` VideoAHE. No raw video evaluation workload to justify this pipeline.
- rejected `75e7772b8698` CFD. No deterministic numerical port in the reviewed cases.
- rejected `f56344bdc3ae` SWE-Carve. Artificial omissions would change our baseline difficulty.
- rejected `a56709b7bafb` Canaries. A sentinel cannot establish prose quality in the December 25 review.
- rejected `fe2a49788fad` Swarms. Parallel versions would conflict with scoped ownership and solo mode.
- rejected `f8607908bd13` Group dynamics. No stable population of concurrent agents here.
- rejected `9e02641e0c59` Bias observers. Self ratings add no demonstrated signal to evidence-based metrics.
- rejected `e0c4f2d72390` Observer collapse. The cue study cannot replace checks on actual task output.
- rejected `157148cc5ece` RAVEN. Existing scoped rules and affected-flow checks cover the sampled revisions.
- rejected `6947a1ffe589` Commit study. Missing attribution makes commit counts unreliable for our task denominator.
- rejected `4b8cb1a917ac` Senior SWE. Generated tests need an independent oracle before replacing fixed cases.
- rejected `2c5fa2174b45` Split selection. No large independent pool of comparable local cases for this estimator.
- rejected `c554da535d2b` Decision assistants. No measured reader outcome for local approval choices.
- rejected `a2735da675a1` Recall. Hosted agents expose no training checkpoints.
- rejected `40b3a3d6eddd` RepoDiet. Local evidence cannot authorize deletion of externally consumed files.
- rejected `4dce3b5252a9` Vibe-It. Full edit journals add retention costs beyond task evidence.
- rejected `d9e29bde3b97` Session Master. Open-task pointers already exist and forced compaction cannot depend on this hook.
- rejected `77e6f8de3b78` Surrogate evaluation. Existing paired preflight covers input identity and no surrogate task is pending.
- rejected `43186fbc4a08` Site obligations. A blanket advisor risks rejecting valid inputs without a matching review case.
- rejected `ba8c87d17b5e` BenchSage. Existing missing-call replay tests the current evaluator without four roles.
- rejected `0ef25c7fb990` Repair attribution. A local before-after count cannot identify individual counterfactual losses.
- rejected `6d19f8fa7261` Ephemeral scripts. A patch alone misses helper effects and cannot replace command approvals.
- rejected `ba715686e4af` Reviewer bias. Manuscript scores do not establish better local prose.
- rejected `20c7166a7e67` Changing requirements. Existing plan reconciliation tracks superseded requirements.
- rejected `937e8feb8dd1` Repair recovery. Affected-flow checks already require retaining working behavior.
- rejected `43feca3d6e6d` Last-place memory. No calibrated local harm budget or hidden oracle.
- rejected `c57d74f74396` RSIBench. Local rule edits require decisions and lack an unseen comparison set.
- rejected `14a5e00762ab` Kernel migration. No corresponding accelerator migration.
- rejected `5b3339c7a345` Completion claims. Current completion checks and recorded first and final results cover the observed failure.
- rejected `730643683bb5` Gzip proofs. No formal specification for the deployment flow and file handling lies outside the proof.
- rejected `f8f948855161` SWE-Xplorer. Comparable states would miss external deployment effects.
- rejected `35e8f19642a7` Environment assessment. A maturity score adds no case evidence beyond local checks.
- rejected `2fe87dcdf077` FastRSI. No local inference runtime to refresh.
- rejected `a94f9f59de84` Oversight. Vendor results cannot establish local coverage or replace approval gates.
- rejected `d2dec447d92c` Code Mode. Current tool descriptions expose the return types and this review read the results.
- rejected `bc1dc5222b5a` Blocked goals. Local permission gates already require stopping on human dependencies.
- rejected `2ce85719d7fb` SSH chat. No matching remote client failure in the daily evidence.
- rejected `2fc8b8ba2ff3` MCP schemas. Remote payload size does not measure our actual model input.
- rejected `d20713eea9b3` Clarification. One desktop report cannot establish local idle costs.
- rejected `fdbfdaf35076` Scope correction. Discussion already grants no execution authority.
- rejected `dee20c8527d7` Effort override. The current follow-up interface lacks that parameter.
- rejected `e0cc2e24eeea` MCP size. Provider bytes cannot fill missing token measurements.
- rejected `f20dc8659549` Drains. No matching drain and daily scans already list failed sources.
- rejected `1753a7a21e28` Investigations. No local Vercel alert trigger or authority for automatic changes.
- rejected `57735817c354` CI identity. The provider-specific task tags have no local runner target.
- rejected `209114a95eed` FEAL. Daily review already preserves unknown observations.
- rejected `b34a84e6d855` Submodules. Worktrees require explicit requests and no nested checkout case occurred.
- rejected `c715d9f7a2d2` Chat limit. No reproducible threshold and local task pointers already support resumption.
- rejected `f92362c21ca0` Audio context. No retained audio workload or supported selective removal.

## Limits

Five scans used 144 requests, 14333841 bytes and 154 seconds. Mistral failed on December 22, 23, 25 and 27. Agent cost is unknown. Paper abstracts support method comparisons only. No replication, local trials, or independent verification of issue reports.

## Changes

This note and local review records only. No implementation or outstanding decision.

## Status and risks

December 29. Existing controls remain in effect. Evidence from other clients may not transfer.

## Portable lesson

Check outcomes directly when a proxy covers only part of the task.

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "practice-weekly-20261228",
  "created": "2026-12-29T14:17:02.130232+03:00",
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
  "evidence": "50 sources compared with local controls, no adoption proposed",
  "updated": "2026-12-29T14:18:45.420736+03:00"
}
```
