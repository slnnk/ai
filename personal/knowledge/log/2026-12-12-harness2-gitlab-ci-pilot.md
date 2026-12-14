---
system: harness2
status: verified
checked: 2026-12-12
tags: [agents, experiment, gitlab-ci]
---
# Harness2 on five historical GitLab CI configuration tasks

## Task

After the [Linux and Helm pilot](2026-12-12-harness2-historical-linux-pilot.md), the user requested a comparison with per-task adaptation and automated checks in one domain. The user authorized up to 45 Codex CLI calls with anonymized scenarios, fixture configurations, AGENTS.md and relevant skill, instruction and general knowledge excerpts through the current ChatGPT login.

## Context and method

Five reconstructed GitLab CI 17.9 configuration exercises follow the order of the previous incidents. Both conditions receive the same user instructions as reference text, selected GitLab workflow constraints, the affected-flow and simplicity sections, the symptom excerpt, and the fixture. The experiments isolate configuration proposals from live systems. Only text returned by the model is evaluated. The answers are GitLab YAML structures encoded as JSON.

The local adapter pins the requested model to `gpt-6.3-astra` with low reasoning effort. It calls the upstream [Harness2 schedule](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/harness2/core/schedule.py) for each task with a shared library. One parallel step at `k=1` uses the ordinary model answer as baseline, probes general and domain rule candidates, generates one composition, runs it and requests reflection. There is only one final candidate. Only the extra guardrails are editable. A library entry requires a supported lesson. The tool environment, interactive retrieval, direct GitLab lint and pipeline execution are outside this comparison.

## Checks fixed before the first call

The first check for each task verifies parseable JSON, filenames and job keys. Five more checks cover each task's relevant configuration fields. Broken input and invalid JSON were rejected, and hand-written reference fixes each passed six checks. Scores are computed locally and kept outside the adaptation context. A required correction is one output with at least one failing check. Counts of failed checks are reported separately.

- [Manual rollback](../../../general/knowledge/gitlab-ci/pipeline-blocked-by-manual-job-allow-failure-false.md) covers the protected approval and template, rollback stage and command, branch rule, manual behavior and effective optionality.
- [Environment identity](../../../general/knowledge/gitlab-ci/environment-name-job-only-variables.md) checks both names, both locks and preservation of other fields.
- [Smoke scheduling](../../../general/knowledge/gitlab-ci/manual-job-with-needs-stays-created.md) covers unrelated jobs, graph edges, artifact source, stage and command, and optional manual activation.
- [Deployment lock](../../../general/knowledge/gitlab-ci/resource-group-serialize-production-deploy.md) covers the parent lock, waiting for the child, child job preservation without inner locks, consumer dependencies, and unaffected parent fields.
- [Target variables](../../../general/knowledge/gitlab-ci/inherited-deploy-target-variables.md) covers unrelated jobs and stage, shadowed variables, command arguments for plan and run, and the absence of added script lines or job fields.

## Execution

The run is local to the temporary directory `/tmp/harness2-ci.3J8Gqwoq`. Files `cases.py`, `checks.py` and `pilot.py` are fingerprinted in `frozen.sha256`. The reference session is included once in the full cycle cost. Token counts are CLI usage records with cached input included in total input. Cycle duration is elapsed time, including overlap between probes.

## Results

The five baseline responses and the five final responses each passed all 30 checks. No response in either group required a correction under those checks. All 40 calls completed in one attempt each. The 10 intermediate probes also passed. All three source fingerprints matched after execution.

| Case | Baseline | Final | Baseline seconds | Cycle seconds |
|---|---:|---:|---:|---:|
| Manual rollback | 6/6 | 6/6 | 13.53 | 73.14 |
| Environment identity | 6/6 | 6/6 | 9.72 | 63.65 |
| Smoke scheduling | 6/6 | 6/6 | 9.18 | 62.42 |
| Deployment lock | 6/6 | 6/6 | 14.44 | 72.04 |
| Target variables | 6/6 | 6/6 | 8.95 | 61.59 |
| Total | 30/30 | 30/30 | 55.82 | 332.84 |

| Condition | Calls | Input | Cached subset | Output | Total tokens |
|---|---:|---:|---:|---:|---:|
| Baseline | 5 | 58,714 | 39,168 | 1,199 | 59,913 |
| Full cycle including baseline | 40 | 573,049 | 295,296 | 7,610 | 580,659 |

The only changed trial rule added timing and artifact checks for the smoke job. The composer dropped it after the trial returned the same configuration. All five final prompts matched their baselines. Four pairs returned identical parsed configurations. The fifth changed only the order of options in two Nomad commands. All reflections returned `NO_ENTRY`. The library stayed empty.

## Status and limits

The pilot finished with no observed gain on these fixtures. Full cycles took 5.96 times the elapsed time and processed 9.69 times the tokens including cached input. The token ratio is a usage measurement. No billing data was collected. The exercises were specific about the desired behavior and sometimes the implementation. All baselines reached the ceiling. The pilot provides no evidence about correcting a failed baseline or transfer from saved experience. The task sample is five, with six related checks each.

## Task metrics: 2026-12-12-harness2-gitlab-ci

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-12-harness2-gitlab-ci",
  "created": "2026-12-12T01:35:54.788695+03:00",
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
  "evidence": "Five completed cycles. Results and limits recorded using frozen checks and CLI usage.",
  "updated": "2026-12-12T01:39:43.529542+03:00"
}
```
