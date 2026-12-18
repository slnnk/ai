---
system: agents
status: verified
checked: 2026-12-18
tags: []
---
# December 17 practice decisions and evidence audit

## Task

The user authorized the two proposed changes from [early weekly review 2026-12-17-1](2026-12-17-agents-practice-review-weekly-early-1.md#recommendations). They approved a read-only audit of existing evidence and the wording for diagnosing a changed skill in an independently authorized evaluation. The other 18 decisions remain pending.

## Context

The [December 17 daily metrics review](2026-12-17-agents-daily-metrics-review.md#findings) covers December 16 local time. It records seven closed tasks with final passes, four unknown first results, and six unknown counts for both corrections and unnecessary actions. The matching read-only snapshot was `~/ai-data/agent-metrics/snapshot-2026-12-17.json` with SHA-256 `d1267462853d33f3757e41a133e9949a2d4b7225b99083d8c01875f15b442cdd`.

## Actions

Read each closed task note referenced by the snapshot and the outcome evidence it identifies. Compare the first substantive delivery, user corrections and avoidable actions with their [recording definitions](../../../general/skills/agent-learning/references/operations.md#task-metrics-and-daily-review). Retain unknown for observations unsupported by the available records. Check the proposed skill wording against the failure, adjacent control and transfer criteria. Add the approved wording to the existing skill, update the dated decision task, and record only the two approved results.

## Findings

### Metrics evidence audit

| Closed task | First result | Corrections | Unnecessary actions | Direct evidence and limit |
| --- | --- | --- | --- | --- |
| Second additional weekly review | `fail` | `1` | `1` | The [dated context](2026-12-16-agents-practice-review-weekly-early-2.md#context) identifies the first incomplete deliverable, one user intervention and one avoidable scan-only choice. The collection succeeded, but the result omitted the requested review. [Outcome entry](2026-12-16-agents-practice-review-weekly-early-2.md#task-metrics-agents-weekly-early-20261216-2). |
| Third additional weekly review | `pass` retained | `unknown` | `unknown` | The [task account](2026-12-16-agents-practice-review-weekly-early-3.md#task) records that collection completed successfully before clarification expanded the result. The subsequent [actions](2026-12-16-agents-practice-review-weekly-early-3.md#actions) record the new request. An expansion is insufficient to count a correction. The note does not support a task-wide count. |
| First additional weekly review | `unknown` | `unknown` | `unknown` | The [actions](2026-12-16-agents-practice-review-weekly-early.md#actions) and [findings](2026-12-16-agents-practice-review-weekly-early.md#findings) establish scope and completion evidence. The note does not isolate a first substantive delivery or enumerate task-wide interventions and actions. |
| Deterministic test fixtures | `unknown` | `unknown` | `unknown` | The [test account](2026-12-16-agents-test-clock-fixtures.md#findings) records both end-state suites and disposable controls. The baseline reproductions and mutation checks were part of the task. This evidence does not establish a first delivery or exact action counts. |
| Decisions on the second weekly review | `unknown` | `unknown` | `unknown` | The [decision and verification account](2026-12-16-agents-weekly-decisions-1216-2.md#findings) records decisions, shell measurements and local checks. The user's list of practice decisions defines the work. The account does not delimit a first delivery or support exact counts. |
| Capacity increased to twenty | `unknown` | `unknown` | `unknown` | The [findings](2026-12-16-agents-weekly-practice-capacity.md#findings) verify final limits and test coverage. The later [flexible-capacity request](2026-12-16-agents-weekly-practice-review-flexible-capacity.md#task) has its own task scope and cannot by itself establish the first outcome or counts of the original request. |
| Flexible capacity and shortfall contract | `pass` retained | `unknown` | `unknown` | The [original record](2026-12-16-agents-weekly-practice-review-flexible-capacity.md#task-metrics-agents-weekly-flexible-capacity-20261216) reports first pass. The [findings](2026-12-16-agents-weekly-practice-review-flexible-capacity.md#findings) substantiate contract checks at completion and provide no separate first-delivery artifact or task-wide counts. No conflicting evidence was found. |

The audit supports no changes to historical values. The recorded spread remains two first passes, one first failure and four unknown. One task records one correction and one unnecessary action. The other six counts for each field remain unknown. A final pass cannot establish the first result. An isolated observation cannot establish an exact count or a zero. The lookup was limited to the seven task notes and relevant linked evidence. It did not mine transcripts.

### Skill evidence

The [learning skill](../../../general/skills/agent-learning/SKILL.md#verification-and-review) now records routing, adherence and verification scope as separate observations for an authorized changed-skill check. Observability matters at each boundary. An expected and observed skip is a correct routing result. If no selection or read evidence exists, routing is unknown. A step belonging only to an intentionally skipped procedure does not apply. If the skill did not load when needed, adherence to the unloaded procedure does not apply. The actual deliverable can still be checked for missing required evidence. Preserve the first attempt independently of the recovery.

The [second review](2026-12-16-agents-practice-review-weekly-early-2.md#context) supplies the full-review regression example. The initial result was scan-only, which failed the requested output scope. The note does not show whether the expected skill was loaded at the time, so routing stays unknown. The [recovered result](2026-12-16-agents-practice-review-weekly-early-2.md#findings) contains screening and studies. A nearby control explicitly requests only a discovery scan. The successful initial collection in the [third review](2026-12-16-agents-practice-review-weekly-early-3.md#task) illustrates that narrower scope before the later expansion. A clean future scan-only fixture must spell out the boundary. Routing should skip the full review procedure. Its other procedural steps do not apply. Check only the scan receipt against that request.

For a separate future comparison, freeze the failing full-review case, the nearby scan-only control, the unchanged client, the limits and the scoring rules before running the baseline. Apply the [baseline difficulty check](../../../general/skills/agent-learning/references/operations.md#baseline-difficulty-check). Reserve an independent unseen transfer pair from a different skill boundary. One input must require the changed skill and its associated evidence, while its near neighbor must skip it. Select and freeze that pair separately without exposing its answers or adapting the wording to its results. This check evaluated the interpretation against archived written evidence. It provides no new model result or proof of behavior in a fresh client.

## Changes

Added the three observations to the existing learning skill, recorded the two decisions in the practice monitor, and updated the open [Knowledge base decision task](../../../TODO.md#knowledge-base). The existing [practice discovery map](../../../general/knowledge/knowledge-base/setup-another-pc.md#on-demand-practice-discovery) still describes the unchanged operational workflow.

## Status and risks

Both approved pieces of work are implemented. The metrics audit produced no corrections to apply. The skill change awaits any separately requested live evaluation. The other 18 review decisions remain pending.

## Portable lesson

Keep first delivery, later recovery, and the evidence available for each separate. An expected skip, an unobserved skill decision, and an inapplicable downstream step represent different observations.

## December 18 follow-up

The user approved the dispositions for the 18 pending studies on December 18, 2026. Eight are deferred and ten rejected. The two decisions recorded on December 17 retain their dates and evidence. The earlier pending count describes the state before this update.

The table preserves the original study order and records the reason or condition for each decision. The monthly review will check the eight deferred items against those conditions. The [existing backlog entry](../../../TODO.md#knowledge-base) tracks them together. Any future evaluation or implementation needs its own authorization.

| Study | Decision | Scope or condition |
| --- | --- | --- |
| `54fe15fe2535` | Rejected | Generate supervised clarification conversations. Keep the existing policy. A future approved replay could use a requirement-revealed control if a repeated clarification failure is documented. |
| `51619970bf4b` | Rejected | Change model based on premature completion reports. Decline model or activation changes. Resolve carryover by verifying the requested deliverable directly. |
| `074aa8999c0b` | Deferred | Localize nested-tool delays by layer. Revisit if a comparable local stall recurs. Keep start/end/runner status for an authorized bounded reproduction. |
| `aa3ba23245c2` | Deferred | Compare equivalent hooks with native event evidence. Revisit for a hook mismatch. Compare one successful scoped write and one operation that must not trigger, preserving native payload evidence. No adapter or hook changes now. |
| `0302b901c50c` | Rejected | Add a skill lockfile and restoration client. Decline a second lock workflow. Reuse content verification if an approved third-party skill later requires reproduction. |
| `13777832aa28` | Deferred | Inspect source matching the installed package. Revisit if incompatible documentation yields a verified KB error and the installed source is unavailable. Compare a pinned source claim to the project's locked version. |
| `cf6d643ed44f` | Rejected | Install another browser automation CLI. Decline another CLI. Preserve the reusable fresh-state verification step on a supported browser path. |
| `b4496b43b24c` | Deferred | Pair accessibility and visual desktop evidence. Revisit the desktop mechanism with a supported local application defect involving disagreement between semantic state and visual output. |
| `d063c67bd7f4` | Rejected | Move recovery to a durable hosted runtime. Decline runtime migration. Keep the existing resumption strategy. |
| `ed7df2058ce0` | Rejected | Build a graph orchestrator for research workflows. Decline framework adoption. Retain the idea of deterministic receipt checks in the existing helper. |
| `5bf9dea83439` | Rejected | Allow live harness self-updates. Decline automatic live rewrites. Preserve controlled change and explicit rollback. |
| `fe0a13609053` | Rejected | Route recovery through risk-scored models. Decline automated model routing. Current evidence-driven repair covers the transferable effect. |
| `07685c4cfe66` | Deferred | Test which assumption affects a stale-fact decision. At the existing observation review, revisit only if a wrongly applied fact is found. Vary one condition (such as version or environment) and expect application only in the matching case. Keep the pending evidence boundary. |
| `0a8ce58e2d72` | Rejected | Render a generated interactive review UI. Decline a generated interface. Reconsider schema-constrained rendering if an authorized consumer needs it. |
| `a22ccccac03d` | Deferred | Query fact validity and evidence date separately. Defer until a concrete retrospective case appears. Compare validity at the chosen date with the later date when it was verified. No graph migration or raw event retention. |
| `cdb69d6dbd26` | Deferred | Verify client incidents against the exact affected build. Revisit on the next verified profile/version discrepancy. Reproduce in the matching installed build with exact profile and record lane-specific outcomes. |
| `e63fcb1f6d72` | Deferred | Require evidence artifacts produced by the tested invocation. Revisit for an authorized generator incident. Use a pre-existing identical-looking artifact and a fresh correct output to distinguish production from mere presence. No new runner. |
| `e9dff8107644` | Rejected | Add library documentation retrieval service. Decline another service. Use installed or upstream source by version for specialized claims. |

## Task metrics: agents-practice-decisions-20261217-1

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-practice-decisions-20261217-1",
  "created": "2026-12-17T23:53:07.928611+03:00",
  "first_result": "unknown",
  "final_result": "pass",
  "state": "closed",
  "kind": "unknown",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "personal/knowledge/log/2026-12-17-agents-practice-decisions-1217-1.md#december-18-follow-up",
  "updated": "2026-12-18T00:06:50.472302+03:00",
  "operations": {
    "weekly-practice-decisions": "2026-12-17T23:53:46.269643+03:00"
  }
}
```
