---
system: nomad-test
status: verified
checked: 2026-12-08
tags: [business-api, public-test, elasticsearch, dns]
---
# Public-test Business API task creation fails on Elasticsearch DNS

## Summary

On December 8, four project 72 requests to create a civil-contract task returned HTTP 500 after passing validation. The Business API could not resolve the shared Elasticsearch hostname through its public-test resolver. From the same allocation, Elasticsearch returned HTTP 200 when curl used the service IP for that host. Public-test DNS recovery remains open in the [central backlog](../../../../TODO.md).

## Evidence

- Allocation `dd8f18a7-143b-94c5-af0b-eb40cb9a56a5`, task `youdo-business-public-test-business-api`, deployed image `master-22317`. The [GitLab pipeline](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/pipelines/144891) maps to `2406f7d3ce8576adfa2668fff8a4a7a350b432b9`.
- Nomad stdout linked project 72 to matching exceptions at 10:36:00, 10:45:19, 10:45:34 and 10:45:50 MSK. The first trace ID was `5d813a3192b81e5e26dca6b18b3a95d0`. All four hit `ContractUploadManager.OnUploadItemUpdated` while indexing the upload row. The Elasticsearch client product check failed on `GET /` with `SocketException (11): Resource temporarily unavailable` for `elastic-b2b.service.vk-test.consul:9200`. The upload row insert precedes indexing and task creation, so the failed attempts could leave internal rows. Database persistence was not checked.
- The allocation resolver `10.18.26.63:53` answered for `postgres.service.public-test.consul`. DNS requests to `elastic-b2b.service.vk-test.consul` and `vault.service.vk-test.consul` timed out. Direct UDP queries to `10.18.26.11–13:8600` returned the ES address `10.18.26.32`. The same allocation received HTTP 200 and `X-elastic-product: Elasticsearch` using curl with `--resolve` for the ES hostname.
- Local automation-services inventory lists three VK Consul forwarders for `vk-test.consul` without explicit ports and the dnsmasq template emits those verbatim. Direct probes from the API allocation to those addresses on port 53 returned no answer. The live forwarding rules were checked during the follow-up below.

## API behavior

The live Swagger response hides `employeeId` and `paidAmount`. The matching deployment source shows that both are accepted, that the active framework agreement is resolved by employee and project, and that `companyId` comes from authentication. The civil-contract validator checks positive `price` and `paidAmount` separately. The civil payment report labels `price` as including personal income tax. The payment path uses the payout amount supplied by the caller and can read the executor's saved payment details. The effective project payout settings and the presence of current payment details were not checked. Dates passed initial validation in the incident and are subject to project settings and the agreement dates.

## Changes and status

Read-only runtime diagnostics and source inspection completed. No task creation, payout, service restart or runtime configuration change was made. No diagnostic operation remains running.

## DNS forwarding confirmed on public-test-linux

Read-only SSH as the inventory user confirmed that dnsmasq is active and the live `/etc/dnsmasq.d/consul.conf` sends `vk-test.consul` to `10.18.26.11`, `10.18.26.12` and `10.18.26.13` without a port. From the host, all three returned connection refused on UDP 53 and the expected Elasticsearch address on UDP and TCP 8600.

The proposed inventory correction appends `#8600` to the three entries in `inventories/vkcloud_public_test/group_vars/nomad_agent_test`. The current checkout and freshly fetched master `17ab455cb` match for the affected inventory, role and playbook. A candidate render changed exactly three directives and passed `dnsmasq --test`. The `vkcloud-public-test.yml` playbook provides the `dnsmasq-conf` tag and the dnsmasq restart handler. Applying the correction and verifying the API remain tracked by the existing TODO. The user asked how to fix the fault, so the repository and live host were left unchanged.

## Manual public-test recovery

The user explicitly requested the manual change after reviewing the three proposed forwarding rules and restart. The first restart loaded a backup from `/etc/dnsmasq.d` and failed with `illegal repeated keyword`. The same extra file prevented the initial rollback restart. The resolver was down from 12:27:43 to 12:28:09 MSK. Moved the backup to `/etc/consul.conf.before-vk-test-port-20261208T092743Z.bak`, applied the three port suffixes, ran the init-script configuration check used by systemd and restarted dnsmasq successfully. The final live diff against the backup contains exactly the three port changes.

Host DNS resolved Elasticsearch and the public-test PostgreSQL control record. From the existing Business API allocation, the default resolver returned both addresses and Elasticsearch returned HTTP 200 without an IP override. The Business API itself was not restarted. No client task or payout was created. The manual recovery is complete. The inventory still needs to record the change or a future Ansible apply can restore the old forwarding rules. The end-to-end task creation check remains pending.
