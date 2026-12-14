---
system: harness2
status: verified
checked: 2026-12-12
tags: [agents, experiment]
---
# Harness2 pilot on historical Linux incidents

## Task

Check whether a rule refined on one historical Linux incident improves diagnosis on a separate held-out incident.

## Context

The [cron case](../../../general/knowledge/linux/cron-d-file-ignored-missing-newline.md) supplied the training evidence. The [systemd-resolved case](../../../general/knowledge/linux/systemd-resolved-route-only-domain-servfail.md) supplied the held-out evidence. Both were reduced to anonymized observations and configuration excerpts. The user authorized model calls through the current Codex ChatGPT login for this pilot.

## Actions

Ran the upstream Harness2 core at revision `6868817518876de8fd170c6a8354daca273b6191` in parallel mode at `k=1`. A temporary adapter used Codex for diagnosis, rule edits, and reflection, and applied model edits only to `guardrails.md`. The held-out baseline ran before adaptation. Its evidence was absent from the training prompts. The final held-out run used the adopted rules with identical task text and evidence. The manually applied five-point checklist covered evidence, cause, patch, configuration ownership, and verification of both public and internal DNS.

## Findings

Both cron runs identified the missing final LF. The baseline proposed changing Jinja's trailing-newline setting with a check for later trimming. The adapted answer stated the limit of the evidence, proposed enforcing the final LF after all transformations, and checked both the generated and installed artifacts. Harness2 recorded this observed change in its experience library. At `k=1`, the single composition was adopted after delivery without a comparative selector call.

The held-out DNS case scored 5/5 before adaptation and 5/5 after it. Both versions correctly proposed `DNSDefaultRoute=yes` with the internal route preserved in the generating role. The adapted version explicitly checked generated and deployed copies. The baseline included a fallback diagnostic for a persistent public lookup failure. Ten Codex sessions completed. One additional attempt was interrupted during a local runner correction and its result was discarded.

## Status and risks

Pilot complete. The case pair exercised rule refinement and transfer, with a more precise training response and no measured held-out score gain. A single held-out answer pair with a baseline at the ceiling cannot estimate repeatability or improvement on harder cases. No proposed changes were applied to live systems.

## Held-out Helm follow-up

With separate user authorization, ran the frozen baseline and the cron-adapted rules on the same anonymized reconstruction of an [atomic Helm install failure with surviving hooks](../../../general/knowledge/helm/atomic-install-failure-leaves-hook-resources.md). The sole deliberate prompt difference was the operating rules. The eight-point checklist was prepared before the calls and kept outside the prompts. No further adaptation ran on this case.

Six Codex sessions were attempted. One session in each arm failed with `workspace routing discovery failed`. The two completed answers in each arm scored 6/8 and 7/8. One answer in each arm explicitly connected successful hook completion to retention under the configured policy. None gave an explicit failure-path verification that demonstrated database storage survived rollback. The two failures were left unscored and there were no retries beyond the authorized six sessions. No cluster commands ran.

## Method review, 2026-12-12

The comparison only covers reuse of a frozen rule about generated configuration. The Harness2 adaptation loop ran on cron alone. Both DNS and Helm used direct Codex calls with a short baseline and a single changed rule. The normal local instructions and KB were outside the test. The Helm task focused on resource lifecycle and data retention, where the cron rule had limited relevance. The pilot cannot establish whether running Harness2 on Helm itself improves results or whether it adds value to the usual workflow.

Reconstructed all six Helm prompts byte for byte from the common instruction, the assigned rules and the same case. The four answer copies matched the successful calls. The DNS checklist was saved after the first DNS response. The Helm checklist preceded the calls, but call order and labels were visible during manual scoring. The CLI model version was neither pinned nor recorded.

Criterion 8 asked for failure-path observations and database retention checks on retry. I required an explicit post-rollback storage check, a stricter interpretation than the written criterion specified. All four responses proposed collecting failure evidence and checking storage on retry. Counting those measures adds one point to each response, yielding 7/8 and 8/8 per arm with the other scores held fixed. This sensitivity check preserves the original scores for traceability. The equal totals describe four responses to one case and cannot establish equivalent performance.
