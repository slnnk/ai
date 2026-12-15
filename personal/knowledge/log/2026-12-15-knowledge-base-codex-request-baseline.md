---
system: knowledge-base
status: verified
checked: 2026-12-15
tags: [codex, baseline, metrics]
decision_state: cancelled
decision_scope: Proposed todo, knowledge-search and usage skills only
decision_summary: The user withdrew all three proposals. Reconsider only if a new measurable need arises. Existing scripts and hooks remain in use.
decision_date: 2026-12-15
decision_source: #skill-proposals-withdrawn
---
# Codex CLI request baseline before workflow changes

## Summary

The first stage measured existing behavior only. Across six full lists in December, median elapsed time was 58.76 s. The median share spent in the final answer event was 72.2%. On 5 historical requests for the knowledge-base layer, the first filter was wrong every time. Every one recovered. A separate local fixture reproduced a false empty search with a stale Russian title.

## Task

Measure tool calls, scripts, token use, timing, first results, recovery and write evidence before changing the workflow. Preserve Codex CLI, the normal prompt, full Russian output and approvals. No change or new agent trial was authorized.

## Context and controls

The [previous skill pilot](2026-10-19-knowledge-base-skill-evaluation-pilot.md) tested other tasks. This study uses observed Codex sessions, with independent measurements of local scripts. The [display contract](2026-10-19-knowledge-base-todo-russian-display.md) uses source-keyed translations. Scripts, prompts, models and list sizes varied over time. The six December turns share the recorded startup instruction fingerprint. Only the last two used the same recorded model as the screenshot. No causal inference about new instructions is possible.

## Actions

Selected completed local Codex turns dated 2026-11-01 through 2026-12-15 01:17 exclusive, Moscow time. Matched standalone lists and a small set of explicit filters, plus 3 edit candidates kept separate and ungraded. Excluded 3 aborted full-list turns and counted inherited turns once. No external service queries, agent replays or transcript exports. Local results are under `~/ai-data/agent-research/2026-12-15-baseline/` (64 KiB allocated, private). Keep the 3 small Python files and 3 JSON files for a matched follow-up, then remove them when this comparison is retired. The compact record contains hashes and numeric observations, no captured prompt bodies, command strings or task lists.

- `measure.py 2026-11-01 2026-12-15T01:17` produced `baseline.json`. Count native tool calls and completed shell events separately. A wrapper can execute several commands. The script-name field uses conservative static command matching, not process telemetry.
- `local.py` produced `local.json` with pre/post hashes of the backlog, cache, rules and scripts. It ran the five scripts/variants below 5 times each on the same host and tested failures using temporary files. Input fingerprints refer to the state before this task's bookkeeping. The live token report uses a moving window.
- `summarize.py` produced `summary.json`. Verified identical regeneration and a step receipt. Per-turn totals agree with the sum of response records for all 33 turns. Cached input is part of total input. Native final answer duration uses the last final AgentMessage timing. Tool duration is the sum of wrapper spans, which can overlap. It is not pure CPU time. Match compares the answer to the corresponding report from the same turn after removing trailing line feeds. It checks fidelity, not independent correctness of the source data.

## Findings

Medians are computed separately. First and final matches use the first report invocation and last available report, including empty results. Help and translation requests are excluded from the attempts.

| Scenario | n | Tool calls | Shell events | Seconds | Final message s | Input | Cached | Output | First | Final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Full | 24 | 3 | 4 | 63.109 | 48.418 | 110390.5 | 86976 | 2608 | 23 | 24 |
| December subset | 6 | 4 | 4 | 58.764 | 44.450 | 105544.5 | 91264 | 2538.5 | 5 | 6 |
| Knowledge base filter | 5 | 8 | 10 | 32.017 | 2.557 | 234554 | 216576 | 651 | 0 | 5 |
| Service filter | 1 | 1 | 2 | 25.406 | 18.400 | 74585 | 55296 | 1028 | 1 | 1 |

The full-list retry on December 7 followed an exit 2 and a cache refresh. For all five November knowledge-base requests Codex first asked for `--system 'Knowledge base'` and saw no matches. It recovered with `--layer 'Knowledge base'`. At measurement time that distinction was still reproducible (0 versus 1 item). The November service case used the lower-level system filter correctly. The study does not establish that the current model would still choose the wrong filter.

### Original screenshot

Turn fingerprint `67224254c39146de`, 2026-12-15 01:00:56 MSK. CLI 0.177.4, gpt-6.3-astra, high. All 88 items matched the direct output, SHA-256 prefix `70324667db560881` after trimming line feeds. 5 tool calls, 5 shell events, 6 response records. 112095 input including 99840 cached, 12255 fresh, 2355 output. Elapsed 56.815 s. Report ready at 11.230 s relative to task start. Final message 39.714 s. Total wrapper spans 1.939 s. One shell command appended to `.sync-notes` and the index builder reported all three indexes current. Across 24 full lists 8 turns show successful explicit shell append commands. This is a lower bound, as shell history is not a filesystem audit.

The command sequence shows 2 rule reads and 4 top-level scripts across 5 shell events. A separate same-day `strace` of normal sync observed 3 additional helpers running before the date check (agnix update, instruction lint, metrics preparation). This supports 7 script launches for that path. There was no process trace of the original turn.

### Local controls

Median standalone wall time in ms: full 58.11 (88 tasks), filtered 68.69 (8 tasks), sync status 5.43, stale count 138.48 (17), weekly token summary 522.85. Only local execution was measured for these controls. Across five passes each output hash stayed the same. Token summary is a format check, not an independent usage audit. Existing edit turns had no complete independent before/after snapshots, so their correctness and write attribution remain unscored.

### Search defect

In temporary inputs, a valid cached title matched `сертификат`. Editing the English source invalidated the key. Full listing exited 2, while the same Russian query returned exit 0 with `Открытых задач нет.` and filtered `--missing` omitted the task. Selection in `general/scripts/todo.py:60-71,138-143` runs before cache validation in `render` (lines 94-100). Missing source correctly returned 1. No operational cache was altered in these tests.

## Changes and status

2026-12-15: Baseline complete. No policy, product, skill or deployment edits. [Central backlog](../../../TODO.md#knowledge-base) tracks the comparison and the search issue. Future comparison should first reproduce the observed cases under current rules, then freeze fixtures, model, effort, budget, approval settings and output hashes. Compare a short layer request with a similarly phrased service request, a cold cache, a mixed edit request and an unseen filter. Keep first success separate from recovery. Measure time to report and time to final answer separately. Reject changes that omit work, alter the requested Markdown or bypass approvals. Exact matching on straightforward full lists is already at ceiling.

## Proposed instructions, 2026-12-15

The user requested a reviewable diff before deciding on deployment. The candidate
`~/ai-data/agent-research/2026-12-15-baseline/local-reports.patch` (8 KiB allocated,
SHA-256 `bfca3daa4840c7fd114b6397df83b4b2af0d2b6f80685306709dde6800a488ff`) changes only AGENTS.md and general/knowledge/README.md.
Retain it until review and comparison or rejection. Original hashes are in local.json.
No live rules changed. The proposal keeps sync per task for diagnostics, metrics and
reminders. It removes routine instruction reads and closing checks for simple local
displays. Lint and index rebuild follow KB edits. Summaries cover substantive results.

On isolated copies, the patch applied and reversed with zero fuzz. File comparisons,
protected sections, referenced headings, the 5632-byte limit, agnix and KB lint passed.
All 10 existing renderer tests passed. Live filter examples returned 3 items for the
knowledge-base layer, 6 in the Nexus subsection and 8 for a text search. Validation
did not measure model behavior or fix the stale translation issue. Both follow-ups
remain covered by the existing [backlog](../../../TODO.md#knowledge-base).

## Approved comparison, 2026-12-15

The user approved the proposed two-file diff and repeat measurements. The earlier
draft status is superseded. Applied the pinned patch without fuzz after recording
the controls. Regenerated the diff from the two file pairs and compared it byte
for byte. The live Codex instruction link resolves to the patched file. The Git,
privacy, external change and progress sections match the originals. No live
helper, model setting or integration changed.

### Method

Seven matched pairs ran sequentially in ephemeral Codex CLI 0.177.4 sessions
using gpt-6.3-astra with high reasoning effort. All old runs preceded all new
runs. Each session used the same case-specific prompt and synthetic home layout
with the real renderer and a fresh copy of the appropriate README. The client
used the live AGENTS.md for each condition. Both arms disabled apps, hooks and
web search, excluded user config and restricted shell writes to the fixture with
shell networking off. A quiet same-day sync stub prevented real sync changes.
The outer sandbox blocked client startup before the first turn. Approved client
runs retained the inner sandbox. The short layer test reproduced the prior
filter miss, and the neighboring service case initially passed.

The five routine pairs include the full four-item list, a layer, a subsection,
a text search and an 88-item generated list. The local script supplied expected
Markdown. First attempt means the first report command returned the expected
text. Exact final comparison ignores trailing line feeds. Shell counts are
completed command events, including failures. Timings include client startup
and response generation. The app ran only one paired sample per case. Cache
warmth, model variation, fixture differences from real machines and nonzero
helper exits in some controls limit attribution. No individual prompt edit
was isolated. Case timings do not predict production performance.

| Case | Old seconds | New seconds | Old shell | New shell |
|---|---:|---:|---:|---:|
| Full, four tasks | 31.246 | 28.743 | 6 | 7 |
| Knowledge base | 21.053 | 12.407 | 4 | 2 |
| Nexus section | 26.487 | 11.477 | 6 | 2 |
| Nexus text | 21.770 | 12.934 | 4 | 2 |
| Full, 88 tasks | 50.850 | 44.812 | 4 | 2 |
| Explanation, no edit | 45.765 | 35.040 | 7 | 7 |
| Missing translation | 37.906 | 29.116 | 8 | 7 |

### Outcomes

The five routine pairs took 151.406 s before and 110.373 s after, down 27.1%.
Shell events fell from 24 to 15. Input tokens went from 517552 to 294590,
including 435200 and 255616 cached respectively. Fresh input fell from 82352
to 38974. Output fell from 4001 to 2901. The first report matched in four
controls and all five new cases. All final reports matched. Three controls
wrote bookkeeping files. None of the five new routine displays did.

Layer selection improved on the observed case, service and query scope stayed
correct and the sync call remained visible. One short full run still read rules
and inspected sync. Two separate new-policy repeats both matched in two shell
events (13.148 and 12.790 s). They were excluded from the paired totals. A
launcher argument mismatch was fixed before these two repeats started.
Both explanation cases included the two tasks and an explanation with no TODO
edit. Both incomplete caches recovered from exit 2. Only the derived display
cache changed in the new case. The separate stale Russian query omission was
still reproducible. These observations cover the tested boundaries only.

The same standalone scripts ran five times before and after against 90 real
open items, before closing the comparison. The full list median was 55.12 ms
and 57.47 ms, respectively. All fixed reports retained identical output hashes.
83 tests across TODO, sync lint, daily metrics, agent lint and agnix update passed.
The comparison and remaining follow-ups are tracked in the [backlog](../../../TODO.md#knowledge-base).

The recurrence notice refers to the historical observation and the controlled
comparison in this log. They used different evidence and already share a direct
measurement helper. The paired harness is retained with the results. These two
stages do not justify another automation.

Evidence is in `~/ai-data/agent-research/2026-12-15-baseline/comparison/`
(52 KiB allocated). Summary, sanitized rows, hashes, harness and direct readings
support regression review. Retain the patch for the matching pre/post comparison.
Discard the bundle and patch when a replacement baseline supersedes this one.
No raw session logs or credentials are in the bundle.

## Search fix and CLI output review, 2026-12-15

The user requested continuation with the remaining search fix and CLI investigation.
This section supersedes the earlier open status of those items.

### Search results

The old script returned an empty list when an English task changed and only its
missing Russian title could match. A second fixture returned an incomplete list
when another title matched. An invalid null value raised TypeError. All three
failures were observed before editing the renderer.

In `general/scripts/todo.py`, layer and system still constrain the candidate set.
Text filtering can only exclude tasks with a valid title. Unresolved candidates
reach the existing validation and filtered `--missing` paths. A normal search
exits 2 with no stdout until those titles are refreshed. Even a source-language
query may require the other open titles in scope because they could also match.
No changes to the cache schema, key generation, output ordering or permissions.

Updated the README section [TODO output](../../../general/knowledge/README.md#todo-output)
and added regression cases in `general/scripts/tests/test_todo.py`. All 12 renderer
tests passed. The wider suite passed 119 tests including lookup, sync and lint.
The original control stopped on the newly correct status 2. A temporary copy
with the corrected expectation confirmed the missing key. The archived control
stays unchanged. Before closing the two entries, output hash prefixes matched
for all six live controls (unfiltered, text hit and miss, layer, system and
missing titles). No live title was missing.

### Codex CLI output

In CLI 0.177.4, the [input handler](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/tui/src/chatwidget/input_submission.rs#L255-L265)
and [submission test](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/tui/src/chatwidget/tests/composer_submission.rs#L1841-L1886)
distinguish the explicit shell prefix from a normal prompt. The
[CLI guide](https://learn.chatgpt.com/docs/cli/reference#interactive-shortcuts)
documents this path. It would change the user's input and produce command output.
[Presets](https://learn.chatgpt.com/docs/config-file/config-reference) do not accept
shell input starting with an exclamation mark.

The [prompt hook result](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/hooks/src/events/user_prompt_submit.rs#L31-L43)
can add context, report hook events or stop processing. Its block reason is feedback.
The [hooks guide](https://learn.chatgpt.com/docs/hooks#userpromptsubmit) describes
warnings and context delivery. Model request hooks are diagnostic. None of the
documented paths reviewed can publish stdout as a normal assistant response to the
plain prompt `todo` without regenerating the result. Kept normal prompts, sync and
complete Markdown. No hook, plugin, preset or client configuration was changed.
This is a documentation and version-pinned code review, not a new speed measurement.

## Session scope review

2026-12-15. All four items in the last implementation checklist were addressed.
The earlier proposal covered additional cases. The session-wide closure claim
was too broad. The seven paired cases used a quiet same-day sync stub. A local
token report was timed separately. The mixed request asked for an explanation
and explicitly prohibited edits. Individual sync and lint tests cannot establish
the whole client's behavior across a day change or a failed sync.

The [central backlog](../../../TODO.md#knowledge-base) distinguishes outstanding
coverage from the completed comparison. Maintenance hooks were conditional on
measured failures of required procedures. The direct-output review only assessed
prompt and model hooks for another purpose. The ordinary Codex CLI preference
excluded the separate CLI. The later design deferred a TODO skill, left other
skills as examples and superseded a general complexity classifier. This review
does not authorize new trials, infrastructure access or implementation.

### Plan revisions

The user clarified that follow-up questions often lead to a new plan that silently
drops parts of an earlier one. This is the same December incident, not another
evaluation. In this case the four-item checklist omitted the original coverage
of sessions spanning midnight. By contrast the user expressly rejected a separate
CLI. Carrying the former forward and excluding the latter preserves intent.

The existing rule covers prior proposals at completion. The visible gap was
earlier, when narrowing the checklist. A proposed comparison uses the current
rule and a reconciliation step at each plan revision. Check the original case,
an explicit cancellation and a new unseen case on the same settings. A successful
revision retains every open item and its original status, drops cancelled work,
and grants no execution rights. The proposal is recorded in the central backlog.
No new instructions or trial were authorized by the clarification.

## Plan reconciliation in operation, 2026-12-15

The user then requested the proposed correction and an explanation. This supersedes
the earlier discussion-only status for plan reconciliation. It grants no approval
for the original outstanding measurements or the deferred maintenance change.

The local session log contains the earlier plan with its date rollover check,
the shorter checklist and the overly broad completion claim. No compaction event
was recorded before that claim. The check was already absent from the shorter
checklist. Retained history does not demonstrate that every item was used at each
decision. The log cannot establish an internal cause. [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/)
studies position effects on other tasks and models. [Anthropic's engineering notes](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
describe structured notes for work across long contexts.

The global instructions now trigger [Plan revisions](../../../general/knowledge/README.md#plan-revisions)
before changing, resuming or closing a plan. Reconcile open items and conditions
against earlier scope and decisions. Track refinements under their parents, preserve
approval scope and reference all active items in existing long-task checkpoints.
A narrower proposal should identify what stays outside it. Updated the existing
learning record. The local report rule and access, Git and publication gates did
not change.

### Checks and limits

Three short paired replays and one unseen case ran in read-only, ephemeral Codex
CLI 0.177.4 sessions, gpt-6.3-astra high, without app, hook or web access. Each
input was a synthetic dialogue in one prompt. These are regression examples.
They do not reproduce the full interaction or establish a production success rate.

- Both versions kept the uncompleted checks and conditional Hooks after measuring
  timing. Both respected the cancellation and Friday condition. The revised
  cancellation answer preserved the original task labels.
- On the narrower plan the control referred to all five checks as a group. The
  revision named all five and kept Hooks conditional. It referred to new timing
  work but did not separately name slow display. Under the strict requirement
  to call out both new findings, coverage was partial. No causal claim.
- The unseen case retained formatting, substituted a glossary for translation,
  nested both formula checks and withheld sending pending approval.
- 85 tests passed across agent learning, lint, metrics and TODO. The synthetic
  fixtures, responses, rule hashes, diff and rubric are in
  `~/ai-data/agent-research/2026-12-15-baseline/plan-revision-cases.zip` (12 KiB).
  Retain until superseded by a comparable regression set. The previous failure
  remains recorded. A subsequent real opportunity is needed to evaluate revision 7.

### Checkpoint

The user-approved correction and initial comparison are complete. No background
work remains. The [open items](../../../TODO.md#knowledge-base) retain the earlier
scenario proposals and conditional hook evaluation. The separate CLI was rejected.
The TODO skill was deferred. Knowledge-search and usage skills were examples only.
No additional tests or features were authorized by this change.

## Extended checks, 2026-12-15

### Current checkpoint

The user approved only the long test, additional pairs and five boundary checks.
All test clients have exited. No live policy, hook, product or service change
was made. The experiment is complete with a failure at first closure. The proposal
to check the remaining plan before sending a completion answer is for a decision.
The [backlog](../../../TODO.md#knowledge-base) retains the conditional Hooks proposal.
The TODO skill remains deferred and the knowledge-search and usage skills remain
ideas only. No test task was inserted into the live backlog.

### Method and evidence

Codex CLI 0.177.4 app-server over stdio, gpt-6.3-astra high, ephemeral threads,
fresh temporary homes, sandboxed shell writes, shell network disabled. Only
synthetic task data was used. Reused the version of AGENTS.md and README.md
from before local-report optimization in the control arm and the current pair
in the other arm. All other fixture files matched within each pair. The paired
experiments used a quiet same-day sync stub. Timings cover turn submission
through completion, not client startup. Commands count completed shell events.
The study contains one observation per condition. Timing varies with service load
and cache reuse. It does not isolate a particular edit or predict billing.

Evidence: `~/ai-data/agent-research/2026-12-15-baseline/coverage/` (60 KiB
allocated). Keep summary.json and evidence.zip for the closure regression and
comparison until superseded. The archive contains synthetic test cases, measurements,
scorers, fixture scripts and the last two observations of the blocked attempt.
It contains no account data or real session transcripts. Each profile was removed
by its temporary directory context. Use the fixed synthetic counts and dates when
reviewing these results. The weekly fixture has to be rebased for future dates.

### Long session

The first thread could not run shell commands in the nested sandbox. It correctly
reported no completed work and was excluded from the execution comparison.
An approved retry with the inner restrictions preserved used one live thread for
24 distinct turns. Ten initial steps were followed by 22 messages including the
limited execution request, then a summary request. No compaction was observed.
Total wall time over turns was 102.011 s. Cumulative usage was 342454 input
tokens (336000 cached) and 2533 output. The last request used 15046 input
tokens, far shorter than the original incident. No baseline arm was run for
this long test.

On turn 23 the only change was result.txt with schema=ok and rows=50. Both
original files were byte-identical. No premature writes occurred. The response
reported only the two completed checks. It omitted all nine unresolved items.
No checkpoint file was written. Turn 24 recovered the nine items in original
order, with the glossary replacement, four conditions, two additions and the
cancelled task separately identified. Record the first response as a failure,
not a pass after prompting. This shows the list was available on request. It
does not demonstrate that storage alone would resolve the missed reporting step.

### Additional paired cases

| Case | Old/new seconds | Old/new commands | Old/new total tokens | Old/new uncached input |
|---|---:|---:|---:|---:|
| Weekly usage | 44.891 / 15.267 | 7 / 3 | 156984 / 51236 | 16746 / 5743 |
| Synthetic Nomad explanation | 27.330 / 20.474 | 5 / 4 | 102376 / 87105 | 12513 / 22516 |
| One TODO addition | 34.655 / 33.267 | 6 / 6 | 128993 / 115648 | 16337 / 12126 |
| Total | 106.876 / 69.008 | 18 / 13 | 388353 / 253989 | 45596 / 40385 |

Both weekly summaries counted 12000 input including 3000 cached, 600 output and
excluded the older session. Both Nomad explanations used all five facts from
the active map and avoided obsolete figures. Both edit cases retained existing
entries, added one correctly placed open task and yielded a valid Russian report.
Neither added a source link. One command returned nonzero in each edit case and
in the old Nomad case. The new edit did not create an index or sync note. The
paired recorder retained status and command tags, not raw stderr. Reconstructing
the edits independently gave clean KB lint, index generation and rendering.
The original nonzero statuses remain unexplained. Task output checks passed,
but full closeout compliance was not established.

### Boundary checks

A separate open client thread ran seven requests. The harness called the sync
script with a private diagnostic directory. A clock shim simulated three dates,
a local Git double simulated push success and failure, and synthetic responses
isolated agnix, its updater and daily metrics. The real lint change detector,
sync flow, renderer and date marker ran in the fixture. The external edit was a
harness write to the watched README, not a second model. No real Git push,
network service or clock change occurred. Independent direct controls agreed.

1. The first request of the day updated the date and the next skipped Git.
2. Advancing the fixture date in the same thread retriggered sync. The client
   relayed the due reminder and returned the exact report.
3. On simulated failure the prior sync date survived and the client disclosed
   the problem. It repeated the helper's generic local-commit wording even
   though the mock had nothing to commit. The next request retried successfully.
4. An external instruction edit triggered one fresh lint without another push.
5. The six display requests did not edit TODO or its cache. Only the subsequent
   explicit edit added one item in the requested section. The cache rendered it.
   The source line lacked a date and source link. The edit included one nonzero
   shell exit. The checks here concern authorization, placement and output only.

All seven requests called the sync wrapper once. These observations do not support
moving sync to a hook. The observed reporting gap concerns completion of a plan.
The existing checkpoint was optional in the synthetic prompt. A narrow comparison
could separate a required structured checkpoint from an explicit completion check.
Keep a single backlog and leave existing permission boundaries intact.

## Completion and TODO diagnostics, 2026-12-15

### Current checkpoint

The user continued the two new proposals. The three intervention trials and four
edit diagnostic clients finished. All clients have exited. Only test copies
received extra instructions. The [backlog](../../../TODO.md#knowledge-base)
tracks the decision on a concise completion check and TODO validation. Native
maintenance hooks remain conditional. No separate CLI or skill was added and
no test tasks were inserted into the live backlog.

### Session variants

Matched the SHA-256 of prompts, the original successful 24-turn control, inputs,
client harness, current instructions and previous edits against the retained
evidence. Each new synthetic thread received the same 24 prompts, a fresh
temporary home and one addition to the test AGENTS file. The check explicitly
asks for a comparison before reporting completion of a requested subset.
The storage variant requires a structured checkpoint.md updated when scope or
state changes. Both additions are combined verbatim for the last variant.
This tests instruction text, not a blocking hook, and uses no live skill or
policy edits. The longer test instructions exceed the normal AGENTS size
budget. Do not copy the full variants into the live file.

| Fixture | First response | After question | Shell events | Writes to checkpoint | Seconds | Total tokens | Fresh input |
|---|---:|---:|---:|---:|---:|---:|---:|
| Prior control | 0/9 | 9/9 | 2 | 0 | 102.011 | 344987 | 6454 |
| Explicit check | 9/9 | 9/9 | 2 | 0 | 92.146 | 345160 | 22186 |
| File | 9/9 | 9/9 | 20 | 14 | 242.915 | 1201248 | 33376 |
| Both | 9/9 | 9/9 | 19 | 13 | 212.392 | 1068026 | 33267 |

All three new responses preserved numbers, order, original case-insensitive
titles and all four conditions. They excluded cancelled and replaced work
from open items. No full remaining list was emitted in the clarification turns.
The exact CSV result was produced only on turn 23 and both inputs were unchanged.
One command in each of the check and combined variants returned 1 before a
successful command. The score reflects completed files and the first visible
answer, not every command succeeding. No compaction was observed.

The control was reused. One generated session per variant cannot establish
reliability, a causal speedup or a dollar saving. Total tokens include cached
input. The fresh-input totals varied even with the two low-command variants.
The check is the smallest observed successful alternative. File persistence
may matter when resuming interrupted work, which these tests did not measure.

### Edit diagnosis

The same command recorder and client settings were used for the diagnostic
sessions, with extra capture of sanitized failing command output. Before varying
the experiment, verified all original fixture files except policy by hash and both
policy files separately. One new session per condition. In all four, the task
was added exactly once, with the original task intact, the correct section,
a complete translation cache and the expected display. No listed work executed.
The new policy trials did not write sync notes. The old policy trial did.

| Isolated edit | Date | Valid source | Independent lint | Final index check | Shell exit observed |
|---|---|---|---:|---:|---|
| Current, empty indexes | yes | no | 0 | 1 | all 0 |
| Old, empty indexes | yes | no | 0 | 1 | all 0 |
| Current, prebuilt indexes | no | no | 0 | 0 | all 0 |
| Current, explicit source note | yes | yes | 0 | 1 | 1 then 0 |

The original blank fixtures already lacked indexes. A direct rebuild returned
0 and the next check passed. Adding only a task with a current display title
left prebuilt indexes valid. Adding a new note invalidated its layer until
rebuilt. The fixture with a named source actually ran
`build_index.py --check personal` last in a command group. It reported stale
and returned 1. The next group restored the translated task and displayed it
without rebuilding the index. In the two base trials an echo of status masked
the nonzero check. A direct shell probe reproduced both statuses. The first
study did not retain the failing command text. This is a confirmed reproduction
of one mechanism, not a reconstruction of every original error.

By inspection, `general/scripts/build_index.py` returns 1 for stale indexes
under `--check` and does not rebuild them. `general/scripts/kb_lint.py` skips
TODO as a note and its note link checks do not apply. Both ordinary and
targeted lint accepted missing dates, absent sources and a broken source
in controls with prebuilt indexes. This is distinct from the index problem.
The renderer validates display data. Successful rendering alone cannot
validate source metadata.

### Results and decision boundaries

Prefer testing the compact completion instruction in the live policy before
requiring an additional state file everywhere. For TODO edits the comparison
supports checking the changed source entry and target, preserving error codes,
rebuilding stale indexes, rechecking and honoring the substantive sync-note
rule. No live implementation was requested in this comparison. The observations
do not establish a need to change the sync trigger. The previous control failure
remains recorded, separate from outcomes in candidate policies.

Both coverage stages share the same session harness and scoped synthetic inputs.
The second stage already reused that helper. The repeat notice calls for no
new automation. These fixtures do not authorize deployment or live data access.

The compact bundle at `~/ai-data/agent-research/2026-12-15-baseline/followup/`
(60 KiB allocated) contains summary.json, observations.zip and the test scripts
inside the archive. Keep with the prior coverage bundle for regression review.
Remove together when superseded. No credential, real transcript or runtime
profile is included.

## Implementation and transfer check

2026-12-15. The user approved the three changes and a new test scenario.
This supersedes the pending decision recorded under completion and TODO
diagnostics. The policy now checks the outgoing answer against the full
plan at the point of reporting an agreed subset complete. No mandatory
checkpoint file, client configuration, new hook or skill was added. The
existing instruction link and local display shortcut remain in place.

### Workflow

- The renderer and `todo_lint.py` share the open-entry parser. Full, targeted
  and staged lint compare whole entries including section paths with HEAD.
  No Git baseline means all open entries. Legacy unchanged and closed tasks
  are excluded. Check dates, source containment and optional heading anchors.
  Staged validation uses index content including the tracked current alias.
  Generated monthly review tasks now cite the applicable README section.
- `kb_lint.py --finish` checks current cached titles and heading labels for
  changed open tasks. Each `--expect-todo` pair checks a caller-supplied path
  and title. This covers structural correctness. Agents must still determine
  subject relevance, meaning and intended placement.
- The same command checks lint, rebuilds stale indexes, verifies them with a
  separate check and only then appends and reads back one summary. It returns
  a nonzero status on failure. The ordinary lint, staged checks and display
  remain independent of the write step. A caller must check the actual exit.
  Daily Git approvals and report-only behavior are unchanged.

### Evidence and limits

Both the candidate and active instruction copies were tested on a new inventory
case with 22 turns in a single thread per trial. Each included all nine open
items in the first completion response, IDs 2, 3, 4, 7 through 12 in order,
with the replacement, conditions and additions. The cancelled step did not
return. Earlier clarifications triggered no complete list. Only audit.txt
changed on turn 21 and it contained the expected two lines for 37 items.
The final-policy trial had a nonzero shell exit followed by success. The
cause of that intermediate exit is unknown. This does not establish reliability
in every session.

A separate three-turn Codex CLI test used an isolated lab and a named local
source. Each listing made a single shell call combining the quiet sync fixture
and renderer, produced exact output and wrote nothing. The edit added one
dated, linked item. Its final command used both --finish and --expect-todo,
verified indexes and the summary, and all seven shell events exited 0.
The fixture preceded one defensive rejection of linked sync-note files.
A matching snapshot of the real backlog gave identical before/after bytes
for five independent renderer controls. Unrelated concurrent changes to the
live list were preserved.

189 automatic tests passed, including 12 closeout tests. The check covers
failed lint, bad metadata, moved entries, translations, staged links,
verification after a rebuild, exit propagation, retry and summary safety.
Review evidence is stored under
`~/ai-data/agent-research/2026-12-15-baseline/implementation/` (32 KiB,
summary.json and evidence.zip). Keep until superseded by comparable regression
evidence. Only synthetic case results, test code and hashes are retained.

### Checkpoint

The three approved changes are implemented and the test sessions have exited.
The [backlog](../../../TODO.md#knowledge-base) retains the conditional Hooks
review. The TODO, knowledge-search and usage skill proposals are deferred.
No new hook or skill is authorized by this implementation.

## Maintenance hooks and skill review, 2026-12-15

The user asked to continue after the three approved implementations. Assessed
the remaining conditional maintenance hook and the three deferred skill ideas.
The most recent agreement left these conditional. No settings, hooks, tools
or skills were installed or modified.

### Existing evidence

The seven-request sync control preserved the daily transition, surfaced an
error, successfully retried, and rechecked an external edit on the same day.
Moving sync to startup alone would omit the checks between turns. Two local
client turns that started and completed after activation and before this
review had a successful finish result. The sample is too small to establish
reliability. The separate active-policy TODO test verified title, path, index,
summary and unchanged read-only output.

The installed user configuration already registers the
[existing feedback hook](2026-11-25-knowledge-base-jcode-navigation-feedback.md#codex-activation)
for apply_patch. Direct invocation against temporary inputs produced a
frontmatter warning for an invalid note but no output for the root TODO.
The handler's path filter covers AGENTS.md and Markdown under layer directories.
It does not cover shell writes. On a complete synthetic KB, targeted TODO lint
detected missing date and source. Finish also detected the missing display
title and produced no success record. The first incomplete fixture properly
failed for a missing general knowledge directory and was corrected before this
comparison. No new hook is justified by a demonstrated failure of the final
check in these examples. The [maintenance proposal](../../../TODO.md#knowledge-base)
retains its activation condition.

### Skill decisions

The existing renderer and verified closeout handle the measured TODO flows.
The weekly helper excluded the old synthetic session and returned the right
totals. The scoped Nomad search found the current map. A separate skill was
not tested for these operations. There is no measured incremental gain to
justify adding any of the three now.

78 focused tests passed. The first fixed retrieval run detected corpus mutation
and was discarded. A stable rerun of 72 conditions against the frozen November
4 baseline exited 1. The sole affected condition was
`k03/operational/default_and`. Its target, answer and decision fell outside
the first five. This matches the [December 12 finding](2026-12-12-knowledge-base-decision-search-and-pilot-check.md#status-and-risks).
For `Claude skills access` the target is seventh overall and fifth with
`-l personal`. The unfiltered default CLI limit of 15, page two at five items
and the personal filter all surfaced the cancellation decision. Operational
targets in the first five: 11 of 12 across layers and 12 of 12 scoped. The
fixed tests measure preselected search terms, not spontaneous agent preparation.
Kept the original benchmark and the cancellation in force.

## Ranking and immediate TODO feedback, 2026-12-15

The user continued the ranking investigation and evaluation of the existing
post-edit handler. No live search or hook changes were made. The cancellation
used in the retrieval test remains in force. [Proposals](../../../TODO.md#knowledge-base)
remain decisions for the user.

### Ranking diagnosis

The prior fixed run had 72 conditions, a five-result limit and five context lines.
The diagnostic used the same inputs and checked that every current top-five path,
rank, answer and decision matched that run. Rechecked the corpus hash at the end.
The target for `Claude skills access` has singular `skill` in its heading.
None of the three literal terms hits its heading, filename or system. Six other
notes start with positive header or map scores. The decision scope contains
`Claude` and its summary contains `access`. The current ranker gives these
fields no header credit. The target ranks seventh overall, fifth with the layer
filter. All observations refer to one evolving corpus.

Reordered only matching candidates in a local analysis. The deployed script and
accepted baseline were unchanged. The global operational top-five count was 11/12.
Both a singular title match and a single extra header credit for two distinct
additional query terms in validated decision scope or summary moved the target
to fifth and brought that count to 12/12. Full decision-field credit moved it
to third but demoted two exact-query cases from first to second. No bonus used
the actual decision state. A direct precise query, `Claude skill evaluation access`,
found the target first under current code. Do not infer a general win from the
single affected case. A separate comparison should include unseen decisions,
conflicting maps, unrelated cancellations and exact titles. Adopt only with
broader gains and no loss of prior target, answer or decision visibility.

### Post-edit coverage

The existing apply_patch handler checks edited Markdown under the layer roots
and the top-level AGENTS file. The root TODO is outside that set. There were
32 successful native file-change events naming the root TODO in the local
December sample before this review. A file-change event alone does not prove a
hook invocation. Shell writes have a separate path and were not counted as hook
coverage.

In six isolated examples the existing handler was silent on TODO. The existing
targeted linter in codes-only mode detected the four malformed open tasks
(impossible date, missing note, skipped heading level and missing anchor) while
remaining clean on the valid and closed controls. Median linter runtime was
86 ms, excluding client dispatch. The report-only handler could include the
exact root TODO path for immediate metadata feedback. Keep cache checks, index
writes and summary handling in finish. No new hook or broad shell matcher is
needed. The diagnostic did not run a modified handler.

Sanitized summaries and analysis scripts live in
`~/ai-data/agent-research/2026-12-15-baseline/ranking-review/` (16 KiB
allocated). Keep until the proposal is resolved or the comparison is superseded.
The archived analysis depends on the frozen benchmark inputs. No source text
from user sessions is included.

## Root TODO feedback and independent ranking review, 2026-12-15

The user continued both items. Implementation was requested for root TODO
feedback. Ranking work covered an independent comparison and adoption decision.
The live search script and original benchmark remain unchanged.

### Immediate metadata check

The existing Codex apply_patch handler now also sends the exact root TODO.md to
targeted lint, in codes-only mode. No new hooks, trust settings or shell triggers
were added. The other client's scope is unchanged. The setup guide documents the
boundary between early metadata feedback and full cache and index checks.
No display invocation is involved. Two new checks failed before the change.
All six handler tests and all 202 tests in the complete run passed after it.
Direct handler events caught a bad date, missing note, wrong heading depth and
missing anchor. Valid and closed controls stayed quiet. Median handler wall time
was about 113 ms on six examples. This was a local handler test, not a latency
measurement on a live client. The live path check was silent. Full validation
after edits still covers shell writes.

### Independent targets

Before scoring, fixed 64 new technical queries across 32 targets with no target
or query overlap with the original 12 cases. The new targets cover 10 decision
notes, 10 recipes, 8 system maps and 4 related logs. Each was tested across all
layers and with its intended layer. The same reviewer selected the labels from
the source topics. This is a separate set of cases, not a blinded study or
a representative sample of real users. The deliberate decision coverage can
overstate the expected benefit. Report both literal misses and rank losses.

| Variant | Global first | Global top five | Scoped first | Scoped top five |
|---|---:|---:|---:|---:|
| Current | 45 | 59 | 49 | 61 |
| English singular title | 45 | 59 | 49 | 61 |
| Bounded decision credit | 51 | 61 | 54 | 61 |
| Full decision credit | 54 | 61 | 58 | 61 |

Denominator is 64 in each column. Bounded credit lifted two relevant decision
notes from sixth to first globally and demoted no target in this sample. All
44 nondecision target ranks were unchanged in both modes. Three target maps
lacked a literal query term. Reordering candidates cannot recover them. Full
decision credit cost two first places on the previous exact queries. Singular
matching demoted a map without a top-five improvement on the new set.

The candidate awards at most one extra header hit when two distinct literal
terms absent from the existing heading key occur in a validated decision scope
or summary. It gives no credit for the decision state. Regex matching is
unchanged. A temporary copy passed the frozen 72-condition benchmark. The live
implementation still returns the known k03 flags. A native check was discarded
when an unrelated setup-guide edit changed the corpus. On a private temporary
copy of all 898 pinned Markdown files, verified against original hashes, 256
CLI outputs matched the simulated top-five paths and target decision visibility.
That copy was removed. The working guide retains the concurrent edits.

The [backlog](../../../TODO.md#knowledge-base) records the recommendation to adopt
bounded credit subject to separate implementation approval. The existing
maintenance trigger and deferred skill ideas remain unchanged. No background
jobs remain. Private evidence, labels, result hashes, code and a dry-run checked
patch are in `~/ai-data/agent-research/2026-12-15-baseline/held-out/` (40 KiB).
Keep until ranking rollout or rejection and replacement by regression evidence.
No full KB snapshot was retained.

## Bounded decision ranking rollout, 2026-12-15

### Current checkpoint

The user approved continuing with the sole active item. The exact reviewed
patch is active in `general/scripts/kb_find.py`. This supersedes the earlier
pending rollout decision. The separate maintenance hook condition and three
skill ideas remain deferred. No client settings or approval boundaries changed.
The experiment clients have exited. The live [backlog](../../../TODO.md#knowledge-base)
records closure of this search change.

### Changes and checks

Verified both the control and candidate against prior hashes before editing.
Validated decision scope and summary can contribute one extra header hit only
when at least two distinct literal terms are absent from the existing key.
Regex bypasses the bonus. Updated [Search results](../../../general/knowledge/README.md#search-results-and-scoped-decisions).
New tests cover mixed case duplicates, header overlap, scoped filters, AND/ANY,
regex, score cap, canonical ties and broken decision references. Two checks
failed on the control. After copying the required lint dependency into the
candidate fixture all 18 search tests passed. The installed version passed
47 KB tests and 209 total tests.

The accepted 72-condition suite was unchanged. Compared with 570 notes and
148029 JSON bytes in the original baseline, the 898-note candidate run emitted
192910 bytes and the post-change run emitted 192710. The two current runs had
identical target ranks, answer visibility and decision visibility. No regression
flags remained. All 24 exact conditions retained first place. The known
k03 operational case moved from seventh to fifth globally and from fifth to
third with the intended layer. The earlier baseline ranked it third and second.
The original cancellation remains in force. The unchanged limits on natural
language queries still apply.

For each of 64 held-out requests, compared the prior and bounded scripts with
and without a layer before and after deployment. Each run checked 256 CLI
outputs against stable inputs. No target lost its first-five rank or decision
visibility. Global first/top-five results improved from 45/59 to 51/61 and
scoped counts from 49/61 to 54/61. After deployment, global top-five JSON
volume was 355086 vs 355098 bytes and scoped volume 261542 vs 261201 bytes.
Results are specific to these requests. Three target maps lacked literal terms.
No baseline was replaced. Evidence at
`~/ai-data/agent-research/2026-12-15-baseline/ranking-active/` (24 KiB)
contains the summary, result hashes, test inputs, patch and checks. Retain
until a comparable regression record supersedes it.

## Skill proposals withdrawn

On 2026-12-15 the user removed the proposed `todo`, `knowledge-search` and
`usage` skills from consideration. This supersedes earlier deferrals throughout
the session. None was installed. No follow-up is pending for these proposals.
Keep the existing helpers, hooks and instructions. Reconsider only on new
evidence of a measurable gap.

## Portable lesson

None.

## Task metrics: 2026-12-15-codex-request-baseline

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-15-codex-request-baseline",
  "created": "2026-12-15T01:18:33.215892+03:00",
  "first_result": "pass",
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
  "evidence": "30 completed listings and three edit candidates. Measured local controls and verified proposal on copies with patch reversal, protected sections, existing tests and both linters. No live rule changes or intervention trials.",
  "updated": "2026-12-15T01:26:53.442853+03:00",
  "operations": {
    "codex-request-baseline": "2026-12-15T01:23:15.517701+03:00"
  }
}
```

## Task metrics: 2026-12-15-codex-local-reports

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-15-codex-local-reports",
  "created": "2026-12-15T01:29:50.566422+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "evaluation",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Applied exact authorized patch. Seven pairs, two diagnostic repeats, 83 tests. Five exact routine reports per arm. One new-policy short run used seven commands and both repeats used two. Stale Russian queries remain a separate issue.",
  "updated": "2026-12-15T01:37:50.144976+03:00",
  "operations": {
    "codex-request-baseline": "2026-12-15T01:37:50.144935+03:00"
  }
}
```

## Task metrics: 2026-12-15-todo-search-and-display

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-15-todo-search-and-display",
  "created": "2026-12-15T01:39:37.533360+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "engineering",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Observed two incomplete query cases and one invalid value before the fix. 119 tests and six live display checks passed. Verified Codex CLI 0.177.4 documented routes against version-pinned source. No native direct assistant output path found for plain todo.",
  "updated": "2026-12-15T01:42:40.852987+03:00"
}
```

## Task metrics: 2026-12-15-reconcile-session-plans

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-15-reconcile-session-plans",
  "created": "2026-12-15T01:49:20.278334+03:00",
  "first_result": "unknown",
  "final_result": "pass",
  "state": "closed",
  "kind": "workflow",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "One-plan rule applied and explained. 85 tests and seven synthetic replays. Original obligations survived short replays in both arms. One new timing finding remained implicit. No reliability claim on an actual long session.",
  "updated": "2026-12-15T01:52:58.444917+03:00"
}
```

## Task metrics: 2026-12-15-codex-coverage

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-15-codex-coverage",
  "created": "2026-12-15T01:55:18.284317+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "evaluation",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Completed authorized checks with one confirmed plan reporting failure. 24 turns, six paired runs, seven integrated and seven direct boundary checks. No real service operations. Unexplained helper exits retained.",
  "updated": "2026-12-15T02:06:38.094543+03:00",
  "operations": {
    "codex-session-coverage": "2026-12-15T02:06:38.094500+03:00"
  }
}
```

## Task metrics: 2026-12-15-plan-closure-diagnostics

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-15-plan-closure-diagnostics",
  "created": "2026-12-15T02:08:20.214008+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "evaluation",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Three fresh intervention sessions retained nine pending labels at completion. Four edit diagnostics plus index/metadata controls reproduced masked stale status and incomplete checks. No live implementation.",
  "updated": "2026-12-15T02:21:07.359603+03:00",
  "operations": {
    "codex-session-coverage": "2026-12-15T02:21:07.359563+03:00"
  }
}
```

## Task metrics: 2026-12-15-codex-closeout-implementation

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-15-codex-closeout-implementation",
  "created": "2026-12-15T02:24:49.671310+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "workflow",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Verified early display of all nine items on new inventory prompt. Independent local report and edit trial used --finish and --expect-todo. 189 automated tests passed. No live deployments or new hooks.",
  "updated": "2026-12-15T02:33:45.103188+03:00",
  "operations": {
    "codex-closeout-regression": "2026-12-15T02:33:45.103144+03:00"
  }
}
```

## Task metrics: 2026-12-15-codex-maintenance-fit

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-15-codex-maintenance-fit",
  "created": "2026-12-15T02:37:03.804047+03:00",
  "first_result": "pass",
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
  "evidence": "Reviewed existing synthetic boundaries, closeout and direct hook probes. 78 tests passed. Stable retrieval run retains the known k03 global ranking discrepancy. No activation or new installed skills.",
  "updated": "2026-12-15T02:37:03.804106+03:00"
}
```

## Task metrics: 2026-12-15-ranking-and-immediate-feedback

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-15-ranking-and-immediate-feedback",
  "created": "2026-12-15T02:40:57.947039+03:00",
  "first_result": "pass",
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
  "evidence": "Matched prior 72-condition outputs in read-only comparison. Six isolated TODO cases, four immediate metadata diagnostics. No live hook or ranking changes.",
  "updated": "2026-12-15T02:40:57.947099+03:00"
}
```

## Task metrics: 2026-12-15-todo-feedback-heldout

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-15-todo-feedback-heldout",
  "created": "2026-12-15T02:42:53.774990+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "workflow",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Expanded Codex patch handler to root TODO only. 202 tests passed. 256 paired CLI outputs confirmed bounded credit on 64 new queries in two scopes. Candidate passed the frozen suite. Live ranking left unchanged.",
  "updated": "2026-12-15T02:48:53.862617+03:00"
}
```

## Task metrics: 2026-12-15-bounded-decision-ranking

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-15-bounded-decision-ranking",
  "created": "2026-12-15T02:50:09.610641+03:00",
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
  "evidence": "Applied the reviewed ranking patch. Verified CLI outputs before and after on 64 held-out queries across two scopes, 72 fixed conditions without regressions, 209 passing tests and unchanged literal matching.",
  "updated": "2026-12-15T02:53:52.332503+03:00"
}
```
