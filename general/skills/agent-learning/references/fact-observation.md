# Local fact observation pilot

Use the existing daily analysis for this pilot. The host can opt into a small
set of local measurements. Both entry points call `agent_metrics.py prepare`;
only a fresh daily snapshot evaluates the registered probes. No additional
startup task, network request, model call or search ranking change is needed.

## What to check

1. Read `fact_observations` if present. A healthy snapshot has a checked count
   and an empty exception list. An error means incomplete observation. Review
   only affected items. A duplicate daily snapshot is not independent evidence.
2. Read the cited section and follow the original evidence. Check what it
   established at the time and whether the claim was broader than that. A
   matching section digest only establishes text stability. A file can be
   correct about one version even when its current replacement differs.
3. Check current evidence separately. Match project, host, user, path, version
   and execution context. For a changing installation, identify which version
   each observation describes. A configured handler does not prove execution,
   trust or success. A changed binary hash does not prove a missing tool.
4. Record the finding and its limits in the daily note. Use a sanitized pointer
   to an existing source. Do not retain transcripts or raw configuration. If
   the signal persists, reference the previous assessment and describe only
   new evidence. Before relying on a disputed fact during a task, check its
   primary source immediately within the existing permissions.

The helper compares an explicitly reviewed baseline with the current
measurement. Its signals are provisional: `consistent`, `disputed`,
`inconclusive` or `excluded`. A changed section calls for rereading. A timeout,
unreadable file or unavailable parser is insufficient evidence. A different
machine or checkout is out of scope. Never infer a decision, override an
instruction, reclassify an entire note or treat a signal as permission to edit.
External verification and permanent adoption remain separate decisions.

## Local controls

Run `python3 ~/ai/general/scripts/fact_watch.py check` on demand for current
signals. Use `pause` to stop future daily checks while preserving the original
measurements, and `enable` to resume. These commands do not change a pending
snapshot. The opt-in file is private, machine-specific and disposable after
the evaluation decision. Keep only the baseline, note references, section
digests and the existing daily receipts.

Enrollment is explicit. With an authorized local fact, read the source and
independently verify the precise measurement before using `register KEY
--source relative/note.md#heading --expected JSON_VALUE`. Only fixed probe
names and typed values are supported. No arbitrary commands or file selectors
are accepted. Re-registration cannot silently replace an existing baseline.
The pilot does not parse unstructured claims or approve inferred rules.
