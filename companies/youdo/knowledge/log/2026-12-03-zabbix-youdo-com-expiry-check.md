---
system: zabbix
status: verified
checked: 2026-12-03
tags: []
---
# Production youdo.com expiry check returns no numeric value

## Findings

Production host 10385 uses Template SSL Cert Check External. The daily external check on the server runs `zext_ssl_cert.sh[-d,youdo.com,443,youdo.com]`. Item 58314 is unsupported. Its error includes `bc: not found` and `Broken pipe`. All five expiry triggers (28562–28566) report that last() cannot evaluate the unsupported item. Their thresholds in days are 0, 7, 15, 30 and 60.

## Actions

Read host, item and trigger configuration and runtime errors through the production API. Certificate validity itself was outside the comparison.

Read-only SSH inspection on sc-zabbix-01 confirmed that the running data-zabbix-server-1 container uses the data-zabbix-server image. Compose builds it from /data/zabbix-server/Dockerfile. Line 4 installs Ubuntu packages and omits bc.

At the user’s request, added bc to the existing package list on line 4 of /data/zabbix-server/Dockerfile on sc-zabbix-01. Read-back confirmed a single package addition. Image build and container recreation require a separate deployment decision.

The user verified bc 1.07.1 in the running server container. A direct invocation under the zabbix user returned 32 days for youdo.com with no diagnostic text. The API still reported item 58314 unsupported and the five triggers unknown at the time checked. End-to-end recovery awaits a fresh Zabbix sample.

## Broken pipe candidate fix (DevOps-930)

The host directory /data/zbx_env/externalscripts is bind-mounted at /usr/lib/zabbix/externalscripts in the server container. The PEM range filter sends every certificate to openssl x509, which consumes one. Tested replacing that filter in both modes with awk that emits only the first PEM certificate and drains the source stream. Ran the candidate from memory as zabbix, with stderr merged into stdout. Expiry output consisted only of 32, 86, 82 and 82 for youdo.com, gitlab.youdo.sg, public-test.youdo.sg and build.youdo.sg respectively; issuer mode also returned on all four. This was a manual test, not a deployed change or a Zabbix poll.

## DevOps-930 recovery verified

After approval, replaced both PEM range filters in /data/zbx_env/externalscripts/zext_ssl_cert.sh on sc-zabbix-01 with the tested first-certificate filter. On December 3 at 18:21:10 Moscow time, four Execute now requests produced fresh supported numeric values: youdo.com 32 days, gitlab.youdo.sg 86, public-test.youdo.sg 82 and build.youdo.sg 82. All 20 expiry triggers have known evaluation state. Only trigger 28566 (youdo.com below 60 days) is in PROBLEM. This supersedes the earlier unsupported-item findings.
