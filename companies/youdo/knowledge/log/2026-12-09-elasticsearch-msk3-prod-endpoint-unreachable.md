---
system: elasticsearch
status: verified
checked: 2026-12-09
tags: [prod, reachability, monitoring]
---
# Production Elasticsearch msk3 endpoint unreachable

## Summary

On 2026-12-09 at approximately 16:13 MSK, Elasticsearch HTTP port 9201 on
`172.24.0.31–33` was unreachable from the workstation VPN and from
`msk3-balancer02`. The balancer is directly attached to the subnet via
`aggi` and reported neighbor state `FAILED` for all three addresses.
No cluster health response was available.

## Task and findings

- The requested name, `msk3-elastic-cls01.youdo.local`, resolved to
  `172.24.0.31`. TCP 9201 timed out from the workstation on all three
  addresses. SSH to the first node also timed out.
- The balancer's GET requests to `/_cluster/health` on all three addresses
  failed to connect. Neighbor resolution failed for each. The same GET to
  the first node from `msk3-backup` timed out.
- The production Zabbix API returned host IDs `10288`, `10290` and
  `10291` with disabled host monitoring and no agent ping history.
- The local team infrastructure documentation at revision `3d96ec6`
  lists these addresses under legacy EFK and B2B. It does not record
  decommissioning for this cluster. Historical runtime evidence is in the
  [July incident note](2026-07-31-elasticsearch-msk3-elastic-cls02-restart.md).

## Status

The endpoint is unreachable from the checked network locations. Node power
state, the cause of the loss of reachability and the current Elasticsearch
cluster state are unknown. No production changes were made.

## Production monolith endpoint verified 2026-12-09

The earlier reachability result applies to the msk3 addresses. Production
Nomad jobs `youdo-web` version 325 and `youdo-svc` version 153 configure
both `Services.Elasticsearch.Youdo` and `Services.Elasticsearch.Seo` as
`http://elasticsearch.service.consul:9201`. The rendered
`local/environment.json` in running allocations for `web-mvcapplication`
and `youdo-svc-tasks` confirms both settings.

Consul reported one passing registration on `sc-elastic-01`
(`172.28.0.157:9201`). The service returned Elasticsearch 6.8.23,
cluster `elastic-new-six`, with HTTP 200 and `green` health, one data node,
64 active primary shards and zero unassigned shards. The same cluster name
appears in the msk3 historical note. A migration or shared cluster identity
was not independently established.

## Elasticsearch Head lookup 2026-12-09

No production Head URL was verified. The production Nomad jobs, Consul
services and mks-infra ingress routes showed no Head service. The current
Elasticsearch node refused TCP 9100. Hostnames with `eshead` under
`infra.youdo.corp`, `youdo.sg` and `youdo.com` resolved through wildcard
DNS and led to Sentry or the public sites. The documented VK test Head route
`http://eshead.test.vk-test.youdo.local/` returned HTTP 200.
