---
system: home-network
status: verified
checked: 2026-12-09
tags: [podkop, trusttunnel]
---
# Cudy: route SammyGuru through Podkop

## Task

The user requested adding `sammyguru.com` to Podkop on Cudy.

## Context

The One UI rollout tracker returned `HTTP 200` on both paths. The direct WAN request timed out after 20,508 bytes. The request bound to the Cudy TrustTunnel interface completed with 440,460 bytes.

## Actions and verification

Added `sammyguru.com` to `podkop.main.user_domains` with the Cudy helper and reloaded Podkop. The helper SSH session returned exit code 9 after reload. Independent verification found exactly one additional domain entry, a running sing-box with a valid configuration, the domain in the generated ruleset, and `main-out` selecting `trusttunnel-out`. A LAN request using Cudy's DNS answer and the returned FakeIP downloaded all 440,460 bytes in 1.1 seconds with `HTTP 200`.

## Changes

Backup on Cudy at `/root/cudy-before-v2fly-sammyguru-20261209/podkop`. Local input, applied helper script and receipt in `~/ai-data/cudy/sammyguru-20261209/` (12 KiB allocated).

## Status and risks

The rule and LAN delivery are verified. No open follow-up.

## Portable lesson

None.
