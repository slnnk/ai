---
system: temporal
status: verified
checked: 2026-12-29
tags: []
---
# Temporal gRPC access from Nomad vk-test

## Task

Determine whether Nomad workers in `vk-test` can use [Temporal](../systems/temporal.md) for email and push workflows.

## Context

The requester reported server 1.31.2, namespace `default` and three days of retention. Actual workflow use was not verified.

## Actions

Read Kubernetes Services, EndpointSlices, Ingress and Traefik routes in VK. Used read-only `nomad alloc exec` in `youdo-notifications-worker-test10` on `vk-ms1-nomad-agent-test-01` for DNS, HTTP and TCP checks.

## Findings

Traefik at `10.18.26.60` exposes 80 and 443. The host routes to `temporal-web:8080`. HTTP returned 200. TCP connections to both `temporal.dev.youdo.corp:7233` and `10.254.181.51:7233` timed out after three seconds. The Kubernetes service name did not resolve there. The frontend ClusterIP has a ready endpoint. No external frontend Service or Temporal Traefik TCP route was found.

## Changes

No infrastructure changes. A separate internal TCP load balancer following the `dev-single/rabbitmq-amqp` pattern would avoid changing shared Traefik. Restrict sources to verified Nomad egress addresses, assign internal DNS and check a read-only Temporal RPC from the worker before handing out an address. This is a proposal only.

## Limits

One allocation sampled. Neither a specific firewall rule nor a usable alternative endpoint was established.

## Task metrics: temporal-nomad-grpc-20261229

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "temporal-nomad-grpc-20261229",
  "created": "2026-12-29T14:14:48.815965+03:00",
  "first_result": "pass",
  "final_result": "partial",
  "state": "open",
  "kind": "unknown",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Requested implementation prepared locally. Five mock module cases and vk-test call passed. Awaiting publication approval.",
  "updated": "2026-12-29T16:12:16.143165+03:00"
}
```

## Local MR preparation

The user requested an MR after explaining future production use. The initial vk-test-only resource proposal became an optional shared module feature enabled only in vk-test. No matching new tracker task was identified. The older deployment ticket was not assumed to own this change.

Announced and created `temporal-grpc-vk-test` from `origin/master` at `978e5f9` in the clean existing `infra-tf` checkout. Proposed commit and MR title: `add an internal Temporal gRPC load balancer for Nomad vk-test`. Proposed description: `В модуле Temporal добавлен внутренний балансировщик для gRPC. В vk-test порт 7233 доступен по конфигурации только с шести узлов Nomad. В остальных окружениях балансировщик по умолчанию выключен.`

Changed six files under `modules/temporal` and `vk-test/temporal.tf`. Cloud allocation avoids guessing an unused IP. The selector and named target port match the live frontend. Six ready Nomad client addresses are configured as /32 entries. Actual source NAT and cloud filtering require runtime tests. After separate approval for apply, use `temporal_grpc_lb_ip` for private DNS and verify allowed and excluded sources. No production module call.

Terraform 1.9.4 formatting and isolated validation passed. Five mock module plans and a mock plan of the exact vk-test call with a namespace stub passed using Helm 2.17.0 and Kubernetes 2.38.0. No backend. CI uses Terraform 1.17.2 for full plans in both roots. Both applies are manual. No staged diff, publication, merge, apply or DNS change. Approval pending.
