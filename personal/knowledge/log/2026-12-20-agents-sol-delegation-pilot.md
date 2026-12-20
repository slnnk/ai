---
system: agents
status: verified
checked: 2026-12-20
tags: [codex, experiment, latency, token-accounting]
---
# Sol delegation latency and token pilot

## Task

Measure elapsed time and token use for direct Astra execution and Astra delegating the same short check to Sol.

## Context

The [current delegation rule](../../../general/knowledge/README.md#economical-tool-use) covers short commands. The user authorized this experiment. A rule change remains a separate decision.

## Actions

- Ran three paired repetitions in Codex CLI 0.179.0. Each run used a fresh main thread running GPT-6.3 Astra at medium effort. The delegated runs added one GPT-6.2 Sol executor at medium effort.
- Both treatments received the same five-row synthetic CSV and the same request to count rows in state `ok` and sum the corresponding amounts. The fixture changed between repetitions. Only the instruction on who should execute the check varied within each pair. The run order was direct first, delegation first, direct first.
- Checked all three pairs through `agent_preflight.run_pair` with `change=prompt`. Used an isolated client home, disabled configured hooks and plugins, and kept the inner CLI read-only. Timed from CLI process launch through exit.
- Verified all six final JSON answers against the fixture, and confirmed one successful shell command in the assigned thread per run. Both treatments used the same Codex tool configuration.
- Recorded the final cumulative usage separately for each thread. Verified that the first cumulative sample in each thread equaled its first request, cumulative totals equaled the sum of increments and per-response counters, and response IDs were distinct between Astra and Sol. The parent CLI usage matched its own rollout.

## Findings

| Pair | Treatment | Seconds | Uncached input | Cached input | Output | Total tokens |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Astra direct | 10.251 | 11,602 | 11,414 | 125 | 23,141 |
| 1 | Astra and Sol | 18.536 | 25,119 | 49,191 | 326 | 74,636 |
| 2 | Astra direct | 10.408 | 11,594 | 11,414 | 118 | 23,126 |
| 2 | Astra and Sol | 14.975 | 24,966 | 35,981 | 243 | 61,190 |
| 3 | Astra direct | 10.157 | 11,572 | 11,414 | 130 | 23,116 |
| 3 | Astra and Sol | 14.525 | 24,963 | 35,978 | 241 | 61,182 |
| Median | Astra direct | 10.251 | 11,594 | 11,414 | 125 | 23,126 |
| Median | Astra and Sol | 14.975 | 24,966 | 35,981 | 243 | 61,190 |

The median paired increase was 4.567 seconds and 38,066 tokens. The median paired ratios were 1.439 for elapsed time, 2.647 for total tokens and 2.157 for uncached input. Astra made two model requests per direct run. Delegation used three Astra requests plus two or three Sol requests.

The initial two attempts failed before a successful shell command because the outer sandbox masked the app-server socket directory. They took 20.295 and 14.373 seconds and consumed 49,994 and 35,095 tokens, respectively. Both attempts were excluded. The approved outer execution resolved the issue while the inner CLI retained its read-only sandbox.

## Changes

Recorded aggregate measurements and task metrics. The experiment made no change to the delegation rule.

## Status and risks

Completed 2026-12-20. The results apply to this short read-only check. They leave the effects on larger tasks, quality over longer sessions, dollar cost and plan quota usage unmeasured.

## Portable lesson

none

## Task metrics: sol-delegation-pilot-2026-12-20

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "sol-delegation-pilot-2026-12-20",
  "created": "2026-12-20T01:29:21.347038+03:00",
  "first_result": "fail",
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
  "evidence": "Three valid pairs passed answer, executor and independent token accounting checks after two excluded sandbox failures. See Findings.",
  "updated": "2026-12-20T01:34:44.564925+03:00",
  "preflight": {
    "8739191ae4e0b8dcbc0a13e4": {
      "change": "prompt",
      "first": "pass",
      "latest": "pass"
    },
    "6ca1f02dc1b5b056c456e4e5": {
      "change": "prompt",
      "first": "pass",
      "latest": "pass"
    },
    "6beddb6c29bb88e35e65dc82": {
      "change": "prompt",
      "first": "pass",
      "latest": "pass"
    }
  }
}
```
