---
system: postgresql
status: verified
checked: 2026-12-07
tags: [docvalidation, nomad, migrations]
---
# Public-test DocValidation template object ownership

Investigated the DocValidation public-test migration after the move. [GitLab job 3351527](https://gitlab.youdo.sg/youdo/microservices/docvalidation/-/jobs/3351527) completed database recreation from the DocValidation template. [Premigration allocation](http://nomad.service.public-test.consul:4646/ui/allocations/8e1d0ba8-fceb-3d3f-d29d-ad6b022de90c/docvalidation-premigrations-public-test/logs) exited 100 on ALTER TABLE public.event with SQLSTATE 42501.

Read-only catalog queries as the configured migration login youdo found all nine public tables and seven sequences owned by postgres in both databases. All seven sequences in the template depend on table columns. The template database itself belongs to youdo. The migration role lacks effective membership in postgres. Restoring table ownership in the template would carry through normal database recreation. Historical restore flags and source database ownership were not established. No external changes.

On explicit user approval, changed the nine verified public tables in the public-test DocValidation template from postgres to youdo in one committed transaction. An independent connection confirmed nine tables and seven owned sequences now belong to youdo. The existing stand database and deployment were outside this change.
