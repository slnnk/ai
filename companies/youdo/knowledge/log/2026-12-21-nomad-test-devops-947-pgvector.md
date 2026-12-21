---
system: nomad-test
status: verified
checked: 2026-12-21
tags: [postgresql, pgvector]
---
# DevOps-947 pgvector on test C2C

## Task

User approved step 1 on test C2C only for [DevOps-947](https://youtrack.youdo.com/youtrack/issue/DevOps-947).

## Context

[Nomad test](../systems/nomad-test.md), postgres.service.vk-test.consul resolved to 10.18.26.39, vk-ms1-pg-c2c-test, PostgreSQL 16.16.

## Actions

After apt simulation installed only `postgresql-16-pgvector=0.6.0-1ubuntu0.1` with `NEEDRESTART_MODE=l`. As postgres in a scratch database ran `CREATE EXTENSION vector` and measured L2 distance between [1,2,3] and [4,6,3]. Dropped the scratch database and verified absence.

## Findings

Version 0.6.0, distance 5, unchanged server start 2026-12-13 06:45:08 UTC. Left test7_youdo-matchmaking untouched (OID 1037816). Migrator privileges untested.

## Changes

Test package only. User approved the original draft unchanged. Posted YouTrack comment `74-126332` and verified exact text by GET.

```text
Тест готов, можно продолжать выкатку на test7. Установил pgvector 0.6.0 на `postgres.service.vk-test.consul` без перезапуска PostgreSQL. В отдельной базе под `postgres` проверил `CREATE EXTENSION vector` и вычисление расстояния между векторами. Базу `test7_youdo-matchmaking` не менял.
```

## Open items

Production steps 2–5 remain proposals pending authorization. No production changes.

## Production assessment (2026-12-21)

User identified selectel-tf and extension `vector`. Read-only SQL on the [C2C endpoint](2026-09-23-selectel-c2c-prod-postgres-access.md) confirmed PostgreSQL 16.15 primary, one replication connection, no Matchmaking database, role youdo without superuser, vector 0.8.0 superuser required and untrusted. No production writes.

At selectel-tf origin/master d7f5de4 the two-node cluster uses session pooling. Append youdo_matchmaking to prod-dbaas/terraform.tfvars to preserve count indices. CONNECT grants for backup and readonly derive from the database list. Scope a Selectel extension resource to this database only because the general C2C block is commented out. Apply prod-dbaas-grants/terraform.tfvars separately after creation. Review plans before applying.

At youdo-matchmaking master efe20d0 the API and pre-migration share ConnectionStrings__Matchmaking in devops/config.yml. InitialProfiles declares vector. Only test deployment found in .gitlab-ci.yml. Production injection point remains unconfirmed. Verify it before rollout. No task branch, code edits or publication.

## Stage 3 publication preparation

User requested MR publication. Created selectel-tf branch DevOps-947-matchmaking-db at origin/master d7f5de4. Proposed commit `add matchmaking database and vector extension`, Ready MR `DevOps-947 add matchmaking database and vector extension`. Prepared exact body and snapshot in ~/ai-data/gitlab-workflow/DevOps-947/selectel-tf/. Used PostgreSQL-specific Selectel resource scoped to the new database. The reviewed diff adds 21 lines across the two terraform.tfvars and prod-dbaas/dbaas_dbs.tf. Local diff check, isolated Terraform validation with Selectel 6.8.0 and stub dependencies, and C2C list checks passed. Existing prod-dbaas/terraform.tfvars formatting difference also present on master. Full validation and plans require CI. Push triggers AI review and MR runs review, validation and plans. Both applies manual. Diff presented for approval, no stage, commit, push or MR yet.

## Stage 3 revision

User found the original resource complex. The first proposal repeated the extension name in the filter and lookup to limit scope. The existing telegram_chat_import.tf index pattern was available and should have been checked before drafting. Reused it to target only Matchmaking and take extension names from tfvars. Compatibility remains filtered by cluster type. This is task-specific feedback. Revised diff adds 23 lines in the same three files. Isolated validate and resource fmt passed. Initial CLI mock was interpreted as a string, corrected to typed JSON and confirmed only pg16-vector selected with PG15 and PG16 fixtures. Snapshot2 replaces the original for approval. Publication pending.

## Approval presentation correction

The revised diff appeared only in an intermediate message. The user requested the actual patch to make approval possible. Include the complete current diff and checks directly in the final approval request. Rechecked the worktree against the revised patch hash, index, formatting and isolated validation. No approval inferred.

## Publication

User approved the revised final diff with `Опубликуй`. Snapshot2 matched. Staged and committed patches matched approved SHA256 79ac1e518211ccbd419428f457795ac17f201f1dc3eb2749e0845fcaf56a56a0 (23 additions in the three reviewed files). Commit 6985012ada976335eba16f2bae89334e393f2035 pushed to DevOps-947-matchmaking-db. [MR 108](https://gitlab.youdo.sg/sysadmins/selectel/selectel-tf/-/merge_requests/108) created and independently verified Ready against master with proposed title, commit subject and body unchanged. Working tree clean. Pipeline 146498 running at verification. No merge or apply. Production rollout and acceptance remain pending separate approval.

## Pipeline 146498 diagnosis

[Job 3403833](https://gitlab.youdo.sg/sysadmins/selectel/selectel-tf/-/jobs/3403833) at 6985012a failed reading existing c2c/youdo_sms_service/readonly grant with Selectel 6.8.0, `could not read response body, %!w(<nil>)`. Partial plan showed only Matchmaking database, backup and readonly CONNECT and vector creation. Both validations and grants plan passed, applies skipped. No retry performed. A transient read failure is possible but unconfirmed.

## Successful plan retry

[Job 3403873](https://gitlab.youdo.sg/sysadmins/selectel/selectel-tf/-/jobs/3403873) supersedes the failed plan on the same commit and pipeline. The grant read error did not recur. Four additions only (Matchmaking database, backup and readonly CONNECT, vector), no changes or deletions. Saved plan and lockfile uploaded successfully.

## Production verification after user apply and merge

User performed apply and merge. Verified GitLab jobs 3403835 and 3403836 succeeded, MR 108 merged to master at a6e38a819909c59a10570efaf826a02b184481f1. Supersedes pending apply and merge status above. Read-only transaction through the documented C2C primary pooler (5433) as youdo verified ownership of youdo_matchmaking, CREATE on database and public schema, CONNECT for youdo, backup and readonly, vector 0.8.0 in public, L2 result 5 and zero non-system tables. No actual application deployment or migration tested. Production notification has not been posted. No rollback indicated.

## Production notification

User approved the proposed update without edits. Verified the previous text before updating comment `74-126332` in DevOps-947. GET confirmed exact final Markdown including endpoint and MR link. This supersedes the pending notification. Application connection and migrations remain unverified until rollout.

```text
На тесте установил pgvector 0.6.0 без перезапуска PostgreSQL. Базу `test7_youdo-matchmaking` не менял.

На проде создал пустую БД `youdo_matchmaking` в кластере C2C, подключил расширение `vector` 0.8.0. Проверил подключение и работу расширения.

`Host=master.93570de9-4f4b-4932-9f57-b641e7ceb290.c.dbaas.selcloud.ru;Port=5433;Database=youdo_matchmaking;Username=youdo`

[MR !108](https://gitlab.youdo.sg/sysadmins/selectel/selectel-tf/-/merge_requests/108)
```

## Closure (2026-12-21)

The user closed DevOps-947 and assigned post-rollout connection and migration checks to the developers. This supersedes the earlier DevOps follow-up. Those checks were not performed by DevOps. No further DevOps work remains.
