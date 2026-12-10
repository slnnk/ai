---
system: home-network
status: verified
checked: 2026-12-09
tags: [samsung, podkop, ota]
---
# Cudy: route the Samsung OTA download domain through Podkop

## Task

Route only the Samsung update download domain through Podkop on Cudy.

## Context

The Galaxy M55 received `HTTP 206` over the existing Wi-Fi path, then repeatedly logged `IDM_DL_TASK_EVENT_RECEIVEFAIL` with `abortCode [503]` and zero bytes saved. The user reported that the download started after enabling TrustTunnel on the phone. Cudy recorded DNS errors for `secakln-fota-dn.samsungdm.com` during the download retries. The hostname resolved via an Akamai CNAME chain.

## Actions and verification

The user requested adding only the domain. Added `secakln-fota-dn.samsungdm.com` to `podkop.main.user_domains` with the established Cudy domain helper. Its SSH process returned exit code 9 after reload. Independent checks confirmed that the UCI file differed from its backup by one entry, sing-box passed configuration validation and was running, and the router returned a FakeIP for the domain. The generated user ruleset contains the domain and routes it to `main-out`, which selected `trusttunnel-out`.

## Changes

Backup on Cudy at `/root/cudy-before-v2fly-samsung-ota-20261209/podkop`. Local input, applied helper script and receipt in `~/ai-data/cudy/samsung-ota-20261209/` (12 KiB allocated).

## Status and risks

The router rule is active. The phone began downloading over its own TrustTunnel before the change. Transfer through the router rule with the phone tunnel off has not been tested.

## Portable lesson

None.
