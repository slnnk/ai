# Operations

## Contents

- [Capture and link](#capture-and-link)
- [Scope](#scope)
- [Retrieval and verification](#retrieval-and-verification)
- [Rule effects](#rule-effects)
- [Verified local steps](#verified-local-steps)
- [Test evidence](#test-evidence)
- [Baseline difficulty check](#baseline-difficulty-check)
- [Pair preflight](#pair-preflight)
- [Evaluation replay check](#evaluation-replay-check)
- [Recurring work](#recurring-work)
- [Daily improvement checks](#daily-improvement-checks)
- [Task metrics and daily review](#task-metrics-and-daily-review)
- [Maintenance](#maintenance)

Use `python3 ~/ai/general/scripts/agent_learning.py <command> --help` for CLI details. `--root` before the command selects an isolated knowledge root for tests; normal operation uses `~/ai`, independently of cwd. Read-only operations must not initialize storage.

## Capture and link

Example with invented, non-sensitive evidence:

```bash
python3 ~/ai/general/scripts/agent_learning.py record \
  --key discussion-before-implementation --event-id example-session-message-4 \
  --scope global --system agent-learning --kind explicit \
  --summary 'Implementation started during a planning discussion.' \
  --expected 'Investigate and produce the requested plan; implement after a request to do so.' \
  --when 'The user asks to discuss a possible implementation.' \
  --exception 'An explicit implementation request authorizes in-scope work.' \
  --counterexample 'After the user requests both agreed changes, implement them within existing approvals.' \
  --decision-point 'The agent edited a file after a request for a plan.' \
  --source 'User correction in example session, message 4' --agent codex
```

New explicit and inferred rules require all three conditions. Describe a real boundary
or use the limit of the stated scope when no other exception is known. A counterexample
tests that boundary and cannot add permission. Keep the condition, exception and concrete
alternative together. Facts, task-only directions and existing records remain compatible.
Use `resolve` with the three fields together to revise applicability with user evidence.
An occurrence can reuse the existing conditions. Supply `--decision-point` for a mistake
on its occurrence or failed verification. Anchor it to a visible choice or action.
Use `--cause` for the supported explanation and `--source` for the evidence location.

Make the authorized canonical edit, then link it:

```bash
python3 ~/ai/general/scripts/agent_learning.py link-rule \
  --key discussion-before-implementation --scope global --target ~/ai/AGENTS.md
```

Linking references a local document; it neither edits that file nor grants execution permission. Inferred hypotheses are not active rules. Resolve unclear meaning before promotion. Rejected conclusions remain historical evidence; adoption requires actual user evidence.

After a user accepts a previously inferred rule, make the authorized canonical edit and record that decision with the same key:

```bash
python3 ~/ai/general/scripts/agent_learning.py resolve \
  --key <existing-key> --scope <scope> --decision adopted \
  --source '<reference to the actual user decision>' --target <canonical-file.md> \
  --expected '<current approved behavior>'
```

Use `resolve` to revise an expectation, with an explicit decision source, rather than creating a new key. Use `--decision rejected` or `superseded` to retain history while excluding an abandoned rule from normal lookup; `query --include-history` exposes those records. Do not fabricate approval for an inferred rule. Prior evaluations remain historical evidence of their own rule revision, not proof of a changed rule. `link-rule` can repair a moved canonical reference after verifying the new file.

Mutation `--dry-run` previews changes without creating directories, locks, or timestamps. A source is provenance, never a shell command.

## Scope

- `global`: cross-agent operating preferences; evidence in personal knowledge.
- `current`: employer-specific evidence in the active current layer.
- `personal`: personal infrastructure and conventions.
- `repo`: exact repository identity and current/personal layer when recording. Supply `--repo` for retrieval.
- `kind=task`: requires `--task-id`; only retrieve with the matching task ID.
- `kind=inferred`: hypothesis, even when repeated; frequency is not authorization.
- `kind=fact`: factual correction; the canonical note retains verification limits.

Reuse a stable key and event ID when another agent reports the same correction. Different wording does not establish a new occurrence. Concurrency protection prevents lost writes; semantic duplication still needs judgment.

## Retrieval and verification

```bash
python3 ~/ai/general/scripts/agent_learning.py query --scope current --system deployment
python3 ~/ai/general/scripts/agent_learning.py query --scope personal --repo /path/to/checkout
python3 ~/ai/general/scripts/agent_learning.py report
python3 ~/ai/general/scripts/agent_learning.py check
```

Read the canonical target. Query uses literal, case-insensitive terms. Try a stable key,
system or alternate keywords. Omitted scope retrieves global rules plus an exact repository
match when supplied. Choose current/personal explicitly for layer-wide rules.

Scope, repository, task ID and decision status filter records before ranking. Exact keys
rank first. Next come matches in current wording, applicability fields or the local
`Decision example` section. The example pointer opens that section even when it contains
only a link. Query searches link labels without following links. All terms must match.
If a term needs an occurrence, evaluation or past decision, the result ranks below
topical matches and names the relevant history collections. Remaining active global
rules are background obligations. Within each group, task, repository and layer
specificity precede recency. Coverage counts all three groups across pages.
`--include-history` also admits rejected and superseded records with their status.

When truncated, follow the shell-quoted next command
(`--offset` with the original filters), or increase `--limit`. Pages assume an unchanged
store; query again from offset zero if records change. A targeted first page is not proof
that all global obligations or canonical rule text were read.

After observing an applicable outcome:

```bash
python3 ~/ai/general/scripts/agent_learning.py verify \
  --key discussion-before-implementation --scope global \
  --event-id example-evaluation-1 --outcome pass \
  --source 'Observed isolated planning scenario; no implementation files changed.' \
  --rule-loaded yes
```

Use `fail` with an evidence-based `--cause` for a violation and `not-applicable` outside scope. A successful record/query/lint command does not demonstrate behavior. Missing or moved canonical targets require repair.

## Rule effects

Use the same verification event for the first attempt and the effect of this revision.
Compare actions at the same decision point. Check the original case and a nearby
counterexample. For each changed rule, record the effect separately from pass or fail:

- `helped` or `hurt` when the comparison isolates a useful change or regression.
- `unchanged` when the action or result is the same on comparable inputs.
- `confounded` when other changes prevent attributing the difference.
- `unknown` when comparison evidence is missing, including historic records.

Supply `--contrast` for any assessed effect. Only use a directional effect when the rule
was loaded and there is evidence of the difference. Keep a mixed or missing result
visible when reviewing the change. Example with two factors changing at once:

```bash
python3 ~/ai/general/scripts/agent_learning.py verify \
  --key review-reminder --scope personal --event-id sample-run-2 \
  --source 'Example task record, first review' --outcome pass --rule-loaded yes \
  --decision-point 'The reviewer checked the rendered output before handoff.' \
  --effect confounded --contrast 'Both the fixture and the review reminder changed.'
python3 ~/ai/general/scripts/agent_learning.py report --key review-reminder --scope personal
```

Inspect previous revisions in the keyed report. Totals apply to current revisions.
Missing comparisons stay unknown. Daily snapshots include decision and effect evidence.

## Verified local steps

Use `agent_metrics.py step` for reusable local outputs when a retry or resumption is
plausible. Give independent steps distinct names under one task ID. Include every input
file, generator and relevant rule. Repeat `--input`, `--rule` and `--output` as needed.
Pass prerequisite outputs as downstream inputs. Describe non-file conditions in
`--context`, including relevant options, acceptance criteria and tool/model versions.
Exclude secrets. The helper also tracks the shared AGENTS.md, KB README and learning
skill with this reference. It stores SHA-256 digests under the metrics data directory
in `steps/`, with one receipt per task and step. Use a temporary `--data-dir` for
disposable trials.

```bash
check=(python3 ~/ai/general/scripts/agent_metrics.py step
       --task-id review-17 --step render --context 'renderer v2, staging schema v1'
       --input spec.yaml --input render.py --rule AGENTS.md --output rendered.json)
"${check[@]}"
# After generating and validating the output, supply the hash from that check.
"${check[@]}" --verified "$input_hash"
```

Exit 0 on lookup means all hashes match. Exit 2 means work or revalidation is needed.
Exit 1 indicates an error such as a missing required input or changed inputs during
verification. Never certify a failed check. Retain the last candidate and the precise
failure locally, preserve successful independent steps, repair the failing portion
and recheck dependent results and the assembled deliverable. A receipt cannot prove
remote state, authorize an action or override fresh dependency requirements.

## Test evidence

Before testing, define the intended suite, selection and relevant inputs.
For local Python runs use [agent_test_evidence.py](../../../scripts/agent_test_evidence.py)
with an already authorized command. Use the same task ID for all attempts,
including focused reruns. Immediately before reporting, check the intended
command and actual counts. The following example assumes eight passes and
one skip. Replace the counts with the observed values.

```bash
evidence=(python3 ~/ai/general/scripts/agent_test_evidence.py)
scope=(--task-id example-work --input src --input tests --input pyproject.toml)
suite=(python3 -B -m unittest discover -s tests -q)
"${evidence[@]}" run "${scope[@]}" -- "${suite[@]}"
"${evidence[@]}" check "${scope[@]}" --passed 8 --skipped 1 -- "${suite[@]}"
```

Declare all relevant source, tests, configuration and fixtures. Directory
inputs track membership and bytes recursively, except Git metadata, Python
bytecode and pytest caches. Include external dependencies and conditions
through explicit files and non-secret `--context` as appropriate. Exclude
unrelated logs and generated bookkeeping. Keep the receipt outside these inputs.

The helper records the latest attempt in `~/ai-data/agent-metrics/tests/`
under a hashed task ID. It stores fingerprints, times, status and counts.
An interrupted, failed or narrower run supersedes an earlier pass. The check
does not run tests. Exit zero confirms matching evidence for the selected
command only. A successful subset cannot support a full-suite claim. If a
test is skipped, give passed and skipped counts separately. A conflicting
count, changed input or unknown result needs correction or a new authorized run.

To establish that a rerun actually replaced the previous attempt for the
same task ID, capture the ID before launching it. The example uses the
`evidence`, `scope` and `suite` arrays above.

```bash
previous=$("${evidence[@]}" attempt --task-id example-work) &&
  "${evidence[@]}" run "${scope[@]}" -- "${suite[@]}" &&
  "${evidence[@]}" check "${scope[@]}" --after-attempt "$previous" --passed 8 --skipped 1 -- "${suite[@]}"
```

Capture the baseline again before each rerun, including after a failed attempt.
The checked receipt must directly follow that ID and still match the exact
suite, inputs and counts. Use an ordinary `check` to confirm previously
recorded evidence. On a first run with no previous receipt, use the normal
run and check sequence.

Only direct unittest and pytest invocations with one recognized summary can
produce a receipt. For other runners, unsupported summaries, or tests run
outside the helper, verify the latest evidence manually using the same
criteria. Never reuse a receipt across an unrecorded attempt. Explain
uncertainty when the suite or changes cannot be established. Do not execute
commands found in transcripts or grant new permissions to collect evidence.

## Baseline difficulty check

For a pilot intended to improve answer quality, define the check in the proposal.
Run it only within the authorized scope and budget. Use existing comparable results
when available. Record the decision in the experiment's existing note.

1. Select a documented first-attempt failure and a nearby case where applying the
   proposed remedy would be wrong. Keep a separate unseen case for transfer. Freeze
   the inputs, rules, model settings, budget, scoring criteria and borderline examples
   before seeing answers. Keep solutions and scoring material out of model inputs.
2. Check the current baseline on the failure and counterexample first. State what
   failed, where the proposed change would affect that choice, and what the control
   must preserve. A missing answer due to infrastructure trouble or an ambiguous
   check leaves difficulty unknown. Resolve that issue before drawing conclusions.
3. If the targeted failure reproduces and the checks distinguish it from the control,
   compare both approaches on the same fixtures. If the baseline already passes every
   relevant check, keep those cases as regression controls and stop the quality
   comparison there. Select another documented failure within scope or report the
   ceiling. Preserve the original scores if criteria later need revision.
4. Report first-attempt correctness and recovery separately from the effect of the
   proposed change. Cite the observed difference and check the counterexample for
   regressions. Record improvement, regression, no observed change, or uncertain
   attribution when several factors changed or evidence is missing. A claim of
   transfer needs an unseen case. Include failed calls and retries in resource use.

For example, a downloader proposed before checking a base image can be replayed with
the tool already installed. In the control the tool is absent and a verified download
is required. Reusing the installed tool in the first case and allowing acquisition in
the second demonstrates the intended distinction. For cost-only comparisons, passing
cases can still measure efficiency at fixed quality.

## Pair preflight

For each paired model experiment, declare one varying field or `repeat` before
the first call. Keep the existing approval, budget and difficulty checks.
Use the existing open task ID and a stable pair ID per case and repetition.
Reuse that ID when correcting a blocked pair. Never relabel a failed comparison
as a repeat to get it through.

Build both specifications from the actual launch inputs in a private temporary
directory. Resolve defaults first. Use relative paths from each JSON file or
absolute paths. Keep secrets out of the specifications.

```json
{
  "prompt": "final.txt",
  "rules": ["instructions.md"],
  "fixtures": {"case.txt": "input.txt"},
  "model": "example-model",
  "effort": "high",
  "tools": ["read"],
  "settings": {"client": "1.0"}
}
```

Use the exact final prompt after rendering. List only separately injected
instruction files in load order. When rules are already embedded in the prompt,
use `rules: []` and compare `prompt`. A changed template that produced the same
prompt must stop. Fixtures map logical names to local files. Tools are a set
of enabled names. Use string pairs for other resolved settings, including
client version and sampling options when applicable. Explicit empty lists
or maps mean none. Stop if a relevant input is unknown or cannot be captured.
Keep unrelated settings fixed even within a group.

In the authorized Python driver, import [agent_preflight](../../../scripts/agent_preflight.py)
from `~/ai/general/scripts` and call the following in place of two direct launches.

```python
results = agent_preflight.run_pair(
    left_json, right_json, task_id=task_id, pair_id=case_id,
    change="rules", launch=launch_snapshot)
```

The callback runs once per side, left first. It receives the checked prompt
bytes, ordered rule bytes, logical fixture names paired with bytes, model,
effort, sorted tool names and sorted setting pairs as attributes. Use these
snapshots directly. Disable implicit overrides and extra instructions. Do not
reread staging files or rebuild the prompt. No model call belongs in preparation.
If the driver cannot use checked inputs, stop before dispatch.

To diagnose the same pair locally without calling a model, use this command.

```bash
python3 ~/ai/general/scripts/agent_preflight.py --task-id TASK --pair-id CASE \
  --change rules left.json right.json
```

The CLI records a check and exits 0 on success or 2 on a blocked comparison.
Always recheck through `run_pair` at dispatch. A prior CLI result is never a
launch receipt. Any error blocks both calls. Resolve the cause and retry within
scope. A callback failure after preflight is a separate execution failure.

The check compares SHA-256 fingerprints of all seven fields. For example,
identical prompts are valid for a model-only change. An extra model change in
a prompt experiment blocks the pair. Only `repeat` permits fully identical
inputs. The helper cannot prove that a client honored its settings or a model
used the supplied rules.

## Evaluation replay check

Before a larger evaluation batch with a changed scorer or tool wrapper, use
three saved cases with expected verdicts fixed in advance. Use one case with
the required tool succeeding, one without its call and one with its failed
execution. Feed the cases through the same wrapper and scorer used by the
batch. Use recorded inputs at the model and tool boundary. Keep this callback
offline and verify separately that a deliberately broken wrapper or scorer
blocks the check.

```python
from agent_preflight import EvaluationCheck, check_evaluation, run_pair

evaluation = EvaluationCheck(evaluate_saved_trace, {
    "valid": saved_required_tool_success,
    "missing_required_tool": saved_trace_without_call,
    "tool_error": saved_required_tool_failure,
})
```

For a paired batch, pass the check to the existing driver.

```python
results = run_pair(
    left_json, right_json, task_id=task_id, pair_id=pair_id,
    change="rules", launch=launch_snapshot, evaluation_check=evaluation,
)
```

For a non-paired batch, call the check before dispatch.

```python
check_evaluation(evaluation)
```

The callback must return the actual verdict as one of the three exact labels.
Map the scorer's actual result if needed. The expected label belongs in the
case table and stays outside the callback input. An incomplete specification,
exception or unexpected verdict raises `Blocked`. Stop before dispatch and
correct the mismatch. This check covers the evaluator's handling of those
cases. Pair preflight still checks the launch inputs for paired experiments.

## Recurring work

Tag repeatable manual work from its first use. Skip steps already covered by a helper.
Append e.g. `--operation build-compare-artifacts` to the closing metrics command, once
per procedure. Reuse an existing key across input changes. Name the system and action,
including the project if behavior differs (lowercase kebab-case, up to 80 characters).
Keep commands, arguments, secrets and personal data out of keys. Describe results in the note.

The second distinct closed task in one layer triggers a notice. Daily `recurrences` cover
new evidence in the interval, including repeated failed evaluations of an active rule
revision. Event counts differ from task counts. Older snapshots may lack this field.

```bash
python3 ~/ai/general/scripts/agent_metrics.py recurrences --layer personal
```

Use `current` for company records. Global rule evidence lives in personal. Review both
examples per group. Apply the same process to untagged repeats found during ordinary work.

1. Read the examples. Confirm separate tasks, same decision and scope, and a case
   where the proposed remedy should stay out. For failures, use the diagnosis in
   [If the error repeats](../SKILL.md#if-the-error-repeats). Keep task-only directions
   local. If causes differ, record why in the existing findings and stop.
2. Check scoped rules including history, KB decisions, the relevant TODO section,
   available commands, scripts, skills and client capabilities. Reuse a working solution.
   Repair a missed invocation before duplicating a tool. Respect refusals and closed
   experiments. Reuse open proposals and skip repeat pitches without material new evidence.
3. Choose a decision example for a missed choice, an existing skill for a procedure
   requiring judgment or a parameterized script for deterministic work. Keep using
   authorized task-local helpers under [Economical tool use](../../../knowledge/README.md#economical-tool-use).
   Consider hooks for demonstrated timing problems or MCP for missing service interfaces.
   Check client support, access and upkeep. Record why a simpler option falls short.
4. Finish the requested work. For a useful new proposal, tell the user which examples
   justify it, what would change and where, its inputs, access and side effects, how to
   verify it and what decision is needed. Keep pending work only in the central TODO
   with a source link. Record a decline there and in the source note. No generated
   command, recurrence or review authorizes installation, execution or publication.
5. After acceptance, implement the agreed scope under the usual gates. Verify a real
   example or sanitized fixture and its counterexample. Check repeat runs and failures
   for executable tools. Document use and removal in the existing workflow. On the next
   comparable task, check actual use, first-attempt correctness, avoidable work and
   regressions against the original examples. Record observed benefit or uncertainty
   in task evidence and use [rule effects](#rule-effects) for rule revisions.

For example, two tasks may compare build artifacts by hand. If both normalize the
same fields and compare checksums, first look for a comparator in the project.
If none covers that input, propose a read-only script with the two manifests as
arguments. Test an identical pair, a changed checksum and an unreadable manifest.
If one task instead evaluates release policy, keep that judgment out of the script.

## Daily improvement checks

Use the existing daily snapshot. For older snapshots review the available evidence
and leave the new checks for the next interval. Do not regenerate pending evidence.

1. Inspect `instruction_review.new` and check `missing` and `weekly` for coverage.
   The collector compares the global instructions, shared README, learning skill
   and this reference. It reports the first observation at 90% of the lint size
   limit and a separate crossing above the limit. Check remaining bytes before
   proposing a shorter rule. Preserve its trigger, exceptions and permissions.
2. For `section-scope`, compare a focused lookup with the full section using the
   referenced headings. Check which nested rules the task actually needs. For
   `duplicate-rule`, inspect both locations and scope. The detector matches
   identical paragraphs or list items of at least 12 words after whitespace
   normalization. Also check for paraphrases or conflicts in related instructions.
   Keep intentional reminders when removing one would hide an important trigger.
3. For `full-reads`, inspect the cited line in the latest weekly usage summary.
   Its top five entries aggregate requested full reads across sessions. A count of
   two or more warrants checking whether a smaller section was sufficient. The
   same name can occur in multiple layers. Neither repetition nor a large section
   proves waste. Check freshness and incomplete coverage. Do not mine transcripts,
   estimate token savings from file sizes or count a rolling window twice.
   The weekly `--kb` report also supplies `repeated-reads` and `large-results`
   for daily review. Check the cited summary line and time pointer. Three
   matching full reads in one context may be an intentional stability check.
   A result over 40,000 characters may be required for a full review. Leave
   intent unknown without independent evidence. Missing, truncated or mixed
   output cannot establish duplicate content. Keep these signals advisory.
   The matcher covers simple full-file `cat` calls and Claude Read. Codex
   wrappers need one statically resolved shell call with a matching result.
   The report compares returned content in memory. An edit, new user message,
   compaction or uncertain operation breaks the sequence. Large results use
   the visible character count, which can differ from the original output.
4. Inspect the task sources in `unnecessary_actions` and compare the examples in
   `recurrences` for repeated errors and manual work. Follow [recurring work](#recurring-work)
   to check existing tools and automation options. An updated note can describe the
   same event. Keep distinct tasks separate and unknown observations unknown.

Record each candidate's impact or reason for dismissal in the existing review.
Raise only new, actionable findings. Reuse an existing proposal when possible.
Give the location, observed cost or risk, smallest change, and a before/after
check including a case that must stay unchanged. Wait for explicit approval
before implementation. After an approved change rerun both cases, record the
result and check the next comparable task under [rule effects](#rule-effects).
Keep any pending verification in the central TODO with a source link. A signal
disappearing alone does not demonstrate improvement.

## Task metrics and daily review

Use an existing task log and a stable task ID. `record` maintains one
`agent-task-metrics-json` block in that note; task metrics survive normal KB sync.
The command validates the store and refuses duplicate IDs across notes. Do not use
session ID alone when a session contains several tasks. Example with synthetic IDs:

```bash
python3 ~/ai/general/scripts/agent_metrics.py record \
  --source personal/knowledge/log/YYYY-MM-DD-agents-example.md \
  --task-id session-example-task1 --kind code --state open \
  --model MODEL --session-id SESSION --evidence 'Task request and scope in this note'
```

At completion use the same command/ID with `--state closed`, evidence-supported
`--first-result pass|fail|unknown` and `--final-result pass|partial|fail|unknown`.
Optional integer counters: `--corrections`, `--unnecessary-actions`, `--critical-events`,
`--tokens`, `--active-seconds`. Omitted counters remain unknown or retain their earlier
value; zero requires evidence. Count distinct substantive corrective interventions,
not required approvals/new requirements. Count unnecessary actions only when their
lack of purpose is supported by evidence. Tokens/time require task-attributable
measurements; never assign a whole multi-task session's usage to each task. Keep
source examples in the note and put only short references in `--evidence`.
`--first-result` describes the first substantive delivered result, not internal test
iterations. A recorded first failure cannot be overwritten by later success.

Normal sync runs `agent_metrics.py prepare` before its same-day Git skip. On first
use it snapshots the previous seven completed calendar days in the host timezone;
later runs cover the interval since the last reviewed boundary, excluding today.
An unfinished snapshot is reused until reviewed; absent days do not create fake
daily reviews. After a delayed review, remaining days enter the next review interval.
Generated snapshots and receipts live in `~/ai-data/agent-metrics/`; `status` is read-only.
Changed task snapshots are not additional tasks; do not sum daily counts as distinct
tasks. The existing token helper supplies a rolling seven-day session-cohort reference,
explicitly not an exact calendar-day or task cost. Missing data remains visible.

For paired experiments, `summary.preflight` counts first and latest decisions
by logical pair in changed tasks. Inspect `preflight` in the task record for
the planned field, first result and latest result under a hashed pair ID.
Distinguish `missing` (no change), `unexpected` (other differences),
`incomplete` (bad inputs) and `pass`. Count pairs once across snapshots.
Passing a check does not establish execution or quality. Report avoided costs
only with independent evidence.

For a pending review, read its JSON and usage reference, then relevant source notes.
Use `new_note.py` for one dated analysis log, in the appropriate layer (company
examples belong in current). Include `## Findings`, `## Actions`, `## Limits` and the
snapshot SHA-256. State counts/denominators, unknown coverage, comparable trends if
available, concrete examples and narrowly supported conclusions. Existing learning
records own corrections; existing TODO items own proposed actions. Do not add new
rules merely to report a metric or infer improvement from silence.

```bash
python3 ~/ai/general/scripts/agent_metrics.py complete --source PATH_TO_REVIEW_NOTE
```

This records the saved review and suppresses further reminders that day. It verifies
the snapshot reference and note structure, not the truth of the analysis. Never call
it before doing the review; leave failed collection/review pending. No model or timer
is launched. Do not copy private raw logs or credentials into metrics. A missing
generated state after machine migration needs explicit reconciliation; never invent
a completed historical review.

## Maintenance

The helper owns its machine format and serializes updates under a lock; use its operations. No historical export, external write, permission expansion, or deletion follows from this workflow. Actions live only in `~/ai/TODO.md`. Run `kb_lint.py` and `build_index.py` after significant work and append `.sync-notes`. Daily sync handles publication; do not commit manually.
