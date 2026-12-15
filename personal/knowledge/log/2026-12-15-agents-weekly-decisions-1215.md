---
system: agents
status: verified
checked: 2026-12-15
tags: [agents, practice-discovery, experiments]
---
# December 15 weekly decisions and offline comparison pilot

## Task

The user resolved the five recommendations in the [December 15 report](2026-12-15-agents-practice-review-weekly-early.md).
The approval for Model Citizen covers an offline pilot. The archived report stays unchanged.

## Context

The [Harness2 review](2026-12-12-harness2-implementation-review.md#what-the-local-runs-establish)
recorded 14 identical additional inputs and one changed prompt. The
[original temporary directory](2026-12-12-harness2-gitlab-ci-pilot.md#execution)
was unavailable. I reconstructed that pattern with the five cited recipe symptoms.
The [separate comparison](2026-12-15-knowledge-base-codex-request-baseline.md#approved-comparison-2026-12-15)
provides seven archived pairs with matched prompts and different instruction bundles.

## Actions

For Model Citizen (`e3132977b7b1`), compare the declared change with the
fields that actually differ at launch. Require both invalid pairs to stop
and both controls to pass. Use Python locally on demand. No model calls,
third-party execution, hooks or changes to the experiment runner.

## Findings

| Declared experiment | Observed difference | Outcome across five fixtures |
|---|---|---|
| Prompt edit lost during assembly | None | 5 stopped |
| Prompt edit with unintended model switch | Prompt and model | 5 stopped |
| Prompt edit delivered | Prompt only | 5 allowed |
| Deliberate repeat | None | 5 allowed |

The reconstruction flagged 14 of 15 inputs when a prompt edit was required.
This tests the documented pattern, not the original bytes or intent of each run.
Checks also allowed model-only and tool-only changes with the same prompt,
rejected a changed repeat and flagged missing effort. All seven archived pairs
passed as instruction comparisons and failed when mislabeled as prompt edits.
The archive records policy hashes, not proof that the agent read each policy.
The tool setting for those pairs follows the shared design. Savings and effects
on answer quality remain unknown.

## Changes

- Merged Minimal Harness (`bf317c69fe1b`) into the existing claim-check evaluation.
  Compare a relevant code edit after successful tests with a bookkeeping-only edit.
- Deferred DeepMind citation checking (`3cf99729223b`) until the January 15, 2027
  monthly review. Keep just this item in the weekly report's deferred list.
- Rejected OrcaReplay (`2a03e6c1bf3c`) because local replay already finds the
  first difference. Rejected Production monitoring with Codex (`f97c52159d7d`)
  because the incident procedure already separates service recovery from access.

## Status and risks

The pilot passed its four criteria. The initial approval covered the pilot.
Later on December 15 the user approved [preflight implementation](2026-12-15-agents-experiment-preflight.md#task).
The [test evidence work](2026-12-15-agents-test-evidence-usage.md#findings)
completed the merged claim-check follow-up. The [central backlog](../../../TODO.md#knowledge-base)
retains the citation review. The [decision index](2026-12-15-agents-practice-decisions.md#findings)
now covers all five studies. The weekly and monthly schedules are unchanged.

## Offline reproduction

Run from the KB root with Python assertions enabled. The last part needs
the December 15 local comparison archive. The reconstruction uses current
symptom text and synthetic settings. The prompt change in the smoke case
illustrates one intermediate trial without attributing it to a particular editor.

```python
from hashlib import sha256
from pathlib import Path
import json

fields = {"prompt", "fixture", "rules", "model", "effort", "tools"}

def check(left, right, change):
    if any(set(row) != fields or not all(row.values()) for row in (left, right)):
        return "incomplete"
    delta = {key for key in fields if left[key] != right[key]}
    if change == "repeat":
        return "pass" if not delta else "unexpected"
    if change not in fields:
        return "incomplete"
    if delta - {change}:
        return "unexpected"
    return "pass" if change in delta else "missing"

def digest(text):
    return sha256(text.encode()).hexdigest()

recipes = ["pipeline-blocked-by-manual-job-allow-failure-false",
           "environment-name-job-only-variables", "manual-job-with-needs-stays-created",
           "resource-group-serialize-production-deploy", "inherited-deploy-target-variables"]
base = Path("general/knowledge/gitlab-ci")
counts = {"missing": 0, "pass": 0}
for name in recipes:
    source = (base / (name + ".md")).read_text()
    symptom = source.split("## Symptom\n", 1)[1].split("\n## ", 1)[0].strip()
    assert symptom
    def render(extra):
        return digest("Review the CI fixture.\n" + symptom + "\n" + extra)
    a = dict(prompt=render(""), fixture=digest(symptom), rules="fixed",
             model="baseline", effort="low", tools="off")
    changed = dict(a, prompt=render("Check timing and artifact dependencies."))
    for arm in ("general", "domain", "final"):
        # The changed intermediate arm is illustrative. Only its case is known.
        apply_edit = name == recipes[2] and arm == "general"
        candidate = changed if apply_edit else dict(a)
        counts[check(a, candidate, "prompt")] += 1
    assert check(a, dict(a), "prompt") == "missing"
    assert check(a, dict(changed, model="other"), "prompt") == "unexpected"
    assert check(a, changed, "prompt") == "pass"
    assert check(a, dict(a), "repeat") == "pass"
    assert check(a, dict(a, model="other"), "model") == "pass"
    assert check(a, dict(a, tools="on"), "tools") == "pass"
    assert check(a, changed, "repeat") == "unexpected"
    assert check(a, dict(a, effort=""), "prompt") == "incomplete"
assert counts == {"missing": 14, "pass": 1}
print("Reconstruction", counts, "four scenarios and four controls x 5 passed")

archive = Path.home() / "ai-data/agent-research/2026-12-15-baseline/comparison"
runs = json.loads((archive / "results.json").read_text())
meta = json.loads((archive / "provenance.json").read_text())
pairs = 0
for key in runs:
    if not key.startswith("old-"):
        continue
    def inputs(version):
        row = runs[version + key[3:]]
        assert row["case"] == key[4:] and row["version"] == version
        assert set(meta[version]) == {"AGENTS.md", "general/knowledge/README.md"}
        assert all(len(s) == 64 for s in [row["prompt"], row["fixture"], *meta[version].values()])
        return dict(prompt=row["prompt"], fixture=row["fixture"], rules=meta[version],
                    model=meta["model"], effort=meta["effort"], tools="fixed-by-design")
    old, new = inputs("old"), inputs("new")
    assert check(old, new, "rules") == "pass"
    assert check(old, new, "prompt") == "unexpected"
    pairs += 1
assert pairs == 7
print("Archived policy pairs passed", pairs)
```

## Portable lesson

none

## Task metrics: agents-weekly-decisions-20261215

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-weekly-decisions-20261215",
  "created": "2026-12-15T05:15:54.669438+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "experiment",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Four cases on five reconstructed fixtures passed. Seven archived policy pairs passed. Verified only citation checking is deferred in monthly input and Minimal Harness is in claim-check.",
  "updated": "2026-12-15T05:18:06.580860+03:00",
  "operations": {
    "agents-compare-experiment-inputs": "2026-12-15T05:18:06.580818+03:00"
  }
}
```
