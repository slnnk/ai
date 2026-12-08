---
system: home-network
status: verified
checked: 2026-12-08
tags: [router, podkop, dns]
---
# Cudy: LinkedIn DNS through the PC tunnel

## Task

Diagnose why the current PC resolves `www.linkedin.com` outside Podkop on Cudy.

## Context

[Home network](../systems/home-network.md) and [the November LinkedIn domain addition](2026-11-15-home-network-cudy-linkedin-podkop.md). The PC is on Cudy Wi-Fi and has an active local `tun0`.

## Actions

Compared DNS responses from Cudy and the PC tunnel with the result of `resolvectl query`. Read the Podkop UCI list and live sing-box selector. Compared ordinary HTTPS with `curl --resolve www.linkedin.com:443:198.18.5.170` from the PC.

## Findings

- Cudy's dynamic list contains `linkedin.com`. Its LAN DNS at `192.168.168.1` and sing-box at `127.0.0.42` both returned FakeIP `198.18.5.170`. Sing-box was running, the Podkop nftables table existed, and the active selector was `trusttunnel-out`.
- Both client links advertise `~.`. Wi-Fi-scoped resolution returned the FakeIP. The `tun0` DNS server `172.30.63.1` returned public addresses `104.18.41.41` and `172.64.146.215`, and the ordinary system resolver returned those addresses with `tun0` as the source.
- Ordinary HTTPS connected to `104.18.41.41` and timed out without an HTTP response. HTTPS pinned to the FakeIP returned HTTP 200.

## Changes

The router and PC configuration were inspected read-only.

## Status and risks

Diagnosis complete for the PC system resolver on December 8. Browser-specific DNS was outside scope. No diagnostic process remains.

## Portable lesson

none

## Task metrics: 2026-12-08-home-network-cudy-linkedin-client-dns

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-08-home-network-cudy-linkedin-client-dns",
  "created": "2026-12-08T12:06:22.277686+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "diagnosis",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Observed client DNS via tun0, verified Cudy FakeIP and HTTPS 200 with that address, and reproduced the ordinary HTTPS timeout.",
  "updated": "2026-12-08T12:06:22.277734+03:00"
}
```
