---
system: postgresql
status: verified
checked: 2026-12-07
tags: [docvalidation, postgresql, scram]
---
# DocValidation PostgreSQL authentication on public-test

## Task

Investigate the SASL authentication failure in DocValidation on public-test. The user excluded an Npgsql update for this incident and identified the working test environment as the reference for PostgreSQL configuration.

## Context

The failure precedes SQL execution. The unauthenticated Nomad allocation API did not return the allocation. Docker inspection on public-test-linux confirmed the exact allocation is running with API image tag `master-856`. Its live connection uses `youdo` and database `docvalidation-public-test` at `postgres.service.public-test.consul:5432`. [Earlier template ownership investigation](2026-12-07-postgresql-public-test-docvalidation-ownership.md) established the migration login and concerns a separate error.

## Actions and findings

Password-free protocol probes as `youdo` returned code 10 for `public-test_DocValidation` at `10.18.26.63:5432` and code 5 for `test_DocValidation` at `10.18.26.39:5432`. Read-only catalog checks confirmed SCRAM and MD5 password verifiers respectively. On public-test, `/etc/postgresql/16/main/pg_hba.conf` places three subnet-wide SCRAM rules before the existing MD5 exception for `youdo`. On test the exception works with an MD5 verifier. The public-test verifier is shared by active sessions across several other databases, including Business and Tochka Proxy.

## Changes and status

The user explicitly approved the role-wide compatibility change on public-test. Preflight verified the existing credential on nine databases and IPv4 loopback. IPv6 loopback had no address and gave no response even before the change.

Moved the existing IPv4 MD5 exception for `youdo` before the generic host rules and added the corresponding exception for `::1/128`. PostgreSQL reloaded successfully. Re-encoded the existing password as MD5 without rotating it. The global `password_encryption` remains `scram-sha-256`. PostgreSQL and DocValidation were not restarted. HBA backup: `/etc/postgresql/16/main/pg_hba.conf.before-docvalidation-md5-20261207T122925Z`.

After the change, independent probes returned MD5 code 5 for the live database, all ten fresh TCP logins succeeded, HBA had zero parse errors, and the original API request changed from HTTP 500 to the application response HTTP 404 `userNotFound`. PostgreSQL showed new sessions on the live DocValidation database. New API logs showed zero occurrences of the original authentication exception in the checked interval. A successful passport lookup for an existing request was not exercised.

## Portable lesson

[PostgreSQL SASL and old Npgsql clients](../../../../general/knowledge/postgresql/npgsql-authentication-method-not-supported-scram.md)
