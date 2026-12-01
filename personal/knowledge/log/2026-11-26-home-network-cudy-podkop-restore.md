---
system: home-network
status: verified
checked: 2026-11-26
tags: [router, openwrt, podkop, trusttunnel]
---
# Cudy: restore the Podkop domain list and routing

## Task

Restore the dynamic custom-domain list from four user screenshots and start Podkop on Cudy.

## Context

[Home network](../systems/home-network.md). On Cudy at `192.168.168.1`, Podkop was stopped with boot enablement retained. The main custom list was disabled and empty. The existing TrustTunnel monitor reported three successful egress probes and no failures.

## Actions

The user confirmed the router backup, restoration of the 78 domains, and Podkop start. Saved the original `/etc/config/podkop` at `/root/cudy-before-podkop-restore-20261126.oHGpHM/podkop`, restored `podkop.main.user_domain_list_type=dynamic` and the 78 `podkop.main.user_domains` entries in screenshot order, committed the UCI package and ran `/etc/init.d/podkop start`.

## Findings

- Read-back matched the 78 ordered entries exactly. Cudy DNS returned FakeIP for 78 of 78 names from Wi-Fi.
- The Podkop startup log shows successful DNS, GitHub and community-list checks. `sing-box check -c /etc/sing-box/config.json` passed, sing-box reports running, and the active selector reports `trusttunnel-out`.
- Wi-Fi HTTPS probes bypassed the PC tunnel using its existing local-port routing exception. The Podkop test endpoint matched Cudy's `tun0` public egress, while the direct control matched Cudy's WAN public egress. The two addresses differed. TMDB and the direct control site returned HTTP 200.
- `telegram.org` and `t.me` received FakeIP, but their HTTPS handshakes were reset on the Wi-Fi probes. Telegram application behavior and the cause of the resets remain unverified.

## Changes

Only the main custom-domain mode and list were changed in persistent UCI. The Podkop start rebuilt effective routing and refreshed the configured lists.

## Status and risks

2026-11-26: configuration and service restoration complete. Telegram HTTPS remains unverified. The change command and all diagnostic sessions completed.

## User-reported failure and read-only follow-up

The user reported that local access failed after restoration. They manually started TrustTunnel on the PC and disabled the Podkop rules. This supersedes the original operational completion assessment. The first check verified forced HTTPS routes and DNS responses for a few targets, without validating ordinary client behavior.

At 18:27 MSK, the custom list was disabled and empty, sing-box was running, and Cudy's monitor had three successful VPN checks. Over the existing Wi-Fi bypass of the PC VPN, the control site, TMDB and `telegram.org` returned HTTP 200. `chatgpt.com` returned HTTP 403. Cudy's local UI returned HTTP 200. The user confirmed that the home server was powered off, so the Lampa and ping timeouts were unrelated to this investigation. The cause of the original outage remains unknown. No settings changed during this follow-up.

## Portable lesson

none

## Task metrics: 2026-11-26-home-network-cudy-podkop-restore

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-11-26-home-network-cudy-podkop-restore",
  "created": "2026-11-26T18:20:02.485948+03:00",
  "first_result": "fail",
  "final_result": "pass",
  "state": "closed",
  "kind": "operations",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "/home/slnnk/ai/personal/knowledge/log/2026-11-26-home-network-cudy-podkop-restore.md",
  "updated": "2026-11-26T18:36:39.763455+03:00"
}
```

## Controlled retry

At the user's request, read-only diagnostics showed Cudy's tun0 went down at 18:23:41 and recovered at 18:23:44. The incident window includes direct-out TCP timeouts and intermittent TLS DNS EOFs. A direct DoT probe from Cudy also timed out once; a later 12-query batch succeeded. These results do not establish a single cause for the loss of access.

The user approved a five-minute retry with automatic rollback unless the normal-client check succeeds. Baseline backup and watchdog: `/root/cudy-podkop-trial-20261126.DFBHcf/`. The DNS upstream and existing failover configuration were kept. At 18:32, the 78-domain list was active, sing-box validation passed, and the selector was `trusttunnel-out`.

The PC's normal DNS returned FakeIP for TMDB, Telegram and t.me. HTTPS sent over Wi-Fi to Cudy returned 200 for TMDB and telegram.org, 302 for t.me, and 200 for the ordinary controls. Cudy returned FakeIP for chatgpt.com while the PC's stub resolver still returned cached public addresses with 194 seconds of TTL at 18:32:52. The same discrepancy did not apply to auth.openai.com, which returned FakeIP immediately. Phone browser verification is pending. The PC VPN was left active.

During the retry, sing-box logged two TLS DNS EOFs for `api.ipify.org`, the hostname used by the failover monitor. The monitor's DNS dependency could cause a healthy tunnel to be classified as down. The user approved switching the check to a certificate-verified HTTPS request to `https://1.1.1.1/cdn-cgi/trace`, bound to tun0. The candidate succeeded three times on tun0 and WAN before the change. Backed up `/usr/libexec/cudy-vpn-failover` to `/root/cudy-vpn-monitor-before-20261126.DPKAJf/cudy-vpn-failover`, installed the update atomically, and restarted only the monitor. The verified SHA-256 of the live script is `adde42468d5b60d0c88e287047afea075bdc6f2c5b2bd9cd44387fa602f87354`. The monitor returned three successes, no failures, and `trusttunnel-out`.

The user confirmed ChatGPT, YouTube and Telegram work on the phone in the requested Wi-Fi test. At 18:36:08 MSK the trial was accepted under the watchdog lock, leaving the 78-domain list enabled and cancelling rollback. The PC DNS cache expired naturally and the system resolver then returned Cudy's FakeIP for chatgpt.com. The PC TrustTunnel client was left active, so routine PC browsing without it is still unverified. The DNS-dependent health check was fixed, but this does not establish the sole cause of the original outage.

## PC with standalone TrustTunnel off

After the user stopped the standalone PC client, ordinary IPv4 HTTPS requests with system DNS and no address or routing overrides returned HTTP 200 for ChatGPT, YouTube, Telegram web and TMDB via Cudy FakeIP. The public control example.org also returned HTTP 200. Cudy remained on trusttunnel-out with three successful checks, no failures and all 78 entries enabled. The user did not need a DNS cache flush. No changes were made in this follow-up, and verification commands exited.

## Session review

The user flagged that the previous local routing work was not reflected in the acceptance test and that querying the powered-off home server was outside the relevant path. For this Cudy case, use the existing FakeIP, DNS-cache and failover findings to select checks. Acceptance evidence is ordinary client traffic on home Wi-Fi without the standalone PC VPN, through the system resolver. Forced-route requests remain useful for isolating a failing component. Keep unrelated LAN services outside the check unless the reported symptom brings them into scope. The first verification attempt remains recorded as failed. The recovery is supported by the user's phone test and the subsequent ordinary PC requests.
