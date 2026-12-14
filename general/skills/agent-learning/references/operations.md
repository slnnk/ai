# Operations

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
