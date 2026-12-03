---
system: gitlab-ci
status: verified
checked: 2026-12-03
tags: []
---
# DevOps-924 C2C production migration workflow

## Task

Investigate [DevOps-924](https://youtrack.youdo.com/issue/DevOps-924), moving manual C2C production migrations into GitLab CI.

## Findings

Reviewed youdo production 6889f8c7 and automation master b1c93508. The GitLab prepare playbook distributes release executables and Vault-populated batch files to both Selectel inventory db hosts. Four batch files run preview or migrate for Pre or Post over six SQL Server and two PostgreSQL databases. They pause and do not stop after individual command failures. Prepare replaces the common deployment directory. The production CI rules allow failure of manual jobs.

## Status

Investigation only. Proposed running each phase once on a designated Windows host through Ansible, verifying the prepared release identity and retaining SQL preview for operator review. The issue has no comments documenting operator checks or exact timing. Production behavior was not tested.

## Docker runner requirement

The user superseded the Windows execution proposal. Four manual jobs belong in migrations between deploy and switchORrollback. Each apply must be unavailable until its matching preview succeeds in the same pipeline. Switch and rollback must remain accessible independently. The current Linux image entrypoint supports migrate only and uses test database naming. Runner connectivity, production authentication and actual GitLab manual-button behavior remain unverified.

## MR preparation

The user approved editing youdo/youdo on DevOps-924-ci-migrations based on origin/master (8302f56e). Prepared CI, the migration image and the production script. GitLab CI Lint rejected native secrets integration on this instance and accepted the final Vault JWT login approach without warnings. All 32 simulated migration commands matched the production BAT parameters and order. Invalid mode, Vault denial and migration failure checks passed. The five switch jobs use prepare as their direct prerequisite in production MRs. Strict manual previews can keep the overall pipeline blocked. Live Vault, database access and manual button behavior are untested. Publication approval is pending. The exact first proposal and patch are retained under ~/ai-data/gitlab-workflow/DevOps-924/youdo for the publication check.

The user selected GitLab CI variables in place of Vault and will provide the values. The revised patch reads PROD_MIGRATIONS_MSSQL_PASSWORD and PROD_MIGRATIONS_POSTGRES_PASSWORD and removes the ID token and image change. CI Lint passed, 32 mock calls used the correct credentials and missing or empty variables stopped execution. The ci-vars proposal supersedes the first snapshot. Publication is awaiting approval.

Group variable inspection confirmed POSTGRES_ADDR_C2C matches the C2C PostgreSQL host and DB_ADDR references it. POSTGRES_YOUDO_PASSWORD belongs to the same PostgreSQL login. Updated the working patch to reuse both group variables. The MSSQL_YOUDO_PASSWORD template uses login youdo, whereas the C2C production BAT uses migration_runer on two SQL Server endpoints. No group or project variable matching either SQL host directly was found. Awaiting a decision on SQL identity before refreshing the publication proposal. No values were recorded.

The user confirmed migration_runer for monolith SQL Server. Escrow Tinkoff master f5cb7ea6 selects MSSQL and TinkoffEscrow. Template master 2ed587dac9d9 sets listYouDo.youdo.local for both production migration phases. The monolith keeps the dedicated LogsExceptions endpoint. The group-vars snapshot binds the current patch for publication approval.

Project variable PROD_MIGRATIONS_MSSQL_PASSWORD was added by the user. GitLab API metadata confirms a masked environment variable with scope *. Database login and runner connectivity remain untested. Publication still awaits the second approval.

The user explicitly approved committing, pushing and opening the Ready MR with the stated CI effects. The staged and committed patch matched the approved group-vars diff. Published da0f66d733dfdfbea202d646f8d2d7a19cd4dbc6 from DevOps-924-ci-migrations to master in [MR !10157](https://gitlab.youdo.sg/youdo/youdo/-/merge_requests/10157). GitLab verified the SHA, title and description, and created pipeline 144777. The production migration jobs require a release MR and manual execution.

Lenochka master 2bf2396 approveAndPrepare plays the deploy prepare job; PipelineComponent renders Play for individual manual jobs. A manual Windows fallback after successful prepare must use the same release and reconcile partial applies before resuming the relevant switch job. A Windows run does not update migration job status in GitLab. This is a source review only.

Lenochka completeRelease directly invokes mergeMr with mergeWhenPipelineSucceeds=false and has no migrations status gate. GitLab project 18 reported only_allow_merge_if_pipeline_succeeds=false. A failed migration job alone does not prevent release completion. Operators must verify the database outcome independently before completing the release.
