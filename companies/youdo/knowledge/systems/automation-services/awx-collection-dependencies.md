---
system: automation-services
status: verified
checked: 2026-12-07
tags: [awx, ansible-collections, execution-environment, galaxy]
---
# automation-services: AWX collection dependencies

## Production AWX project

On December 7 the user confirmed that automation-services runs on the production AWX. The Selectel ingress in mks-infra/awx serves `awx.youdo.corp`. Authenticated production API reads confirmed project 8 and successful [job 32166, Nginx unblock ip](http://awx.youdo.corp/#/jobs/playbook/32166/output), finished December 7 at 15:03 MSK. The job selected execution environment 4 in group default. Kubernetes events recorded scheduling pod `automation-job-32166-bjtnk`, pulling `registry.youdo.sg/youdo/base-images/awx-ee:24.6.1`, starting its worker and stopping it.

The registry tag resolved on December 7 to `sha256:43f8a8c1833380fcca584fe5532275c7170395f441652f584690debe73c862be`, matching [build 3218417](https://gitlab.youdo.sg/youdo/base-images/-/jobs/3218417). That build installed community.general 10.7.9, community.docker 4.8.9, community.windows 2.4.0 and community.hashi_vault 6.2.1. The finished pod had been removed. The events confirm the pulled tag, while the collection versions come from the matching image build.

## VK dev AWX job inspection (2026-12-07)

The authenticated API at `awx.dev.youdo.corp` showed two projects to the inspection account, Demo Project and automation-test-yandex. Successful [job 351](http://awx.dev.youdo.corp/#/jobs/playbook/351/output) belongs to automation-test-yandex. It records instance group default (ID 2, `is_container_group=true`) and execution environment 4, configured as `registry.youdo.sg/youdo/base-images/awx-ee:24.6.1`. Its controller node is an awx-task pod. The separate control-plane environment uses the quay.io image. The earlier mks-infra Deployment inspection concerned a different ingress.

The current registry tag resolves to `sha256:43f8a8c1833380fcca584fe5532275c7170395f441652f584690debe73c862be`, matching the [release build](https://gitlab.youdo.sg/youdo/base-images/-/jobs/3218417). That build lists community.general 10.7.9, community.docker 4.8.9, community.windows 2.4.0 and community.hashi_vault 6.2.1. The job references the tag. A pod image ID for that completed job was not recovered. These results cover the dev instance and its visible project, while automation-services remains outside the observed sample.

## Selectel deployment inspection (2026-12-07)

A read-only check of the AWX Deployments in `admin@mks-infra/awx` found `awx-ee` in the pod template of `awx-task`, with image `quay.io/ansible/awx-ee:24.6.1`. The custom registry image mentioned below is a separate build. Deployment configuration alone does not identify where a particular automation-services playbook ran, which collections it loaded, or whether that job created another pod.

## Factual recheck (2026-12-01)

Fetched `automation-services/master` at `0a337dc5` and `base-images/master` at `06deef7`. The repository still omits `collections/requirements.yml`. The custom EE Dockerfile installs the original three ranges and also `community.hashi_vault >=6,<7`. The live AWX custom resource in `mks-infra/awx` reports `24.6.1`, Running and Successful. Its controller Deployments use upstream AWX images. The particular execution image selected by job templates and the resolved collection versions of current jobs remain unverified.

## Staleness review (2026-11-04)

The local `automation-services` checkout has no `collections/` directory, and the local `base-images/awx-ee/24.6.1/Dockerfile` still installs the documented major-version ranges for all three collections. The AWX image was rebuilt/released during [October recovery](../../log/2026-10-12-gitlab-devops-891-official-hashicorp-releases.md); exact versions observed in September must not be assumed to identify the rebuilt image contents. The production AWX pod and local onboarding behavior were not rechecked.

Last verified: 2026-09-01

## Context

- Repository: `/home/slnnk/git/automation-services` (`git@gitlab.youdo.sg:sysadmins/automation-services.git`).
- GitLab MR: `sysadmins/automation-services!1319`, branch commit `c69876db` (`AP-1756-drop-requirements`), merged into `master`.
- The MR deletes only `collections/requirements.yml`.

## Verified behavior

- Before the MR, AWX detected `collections/requirements.yml` during every project synchronization and downloaded `community.general >=10,<11`, `community.docker >=4,<5`, and `community.windows >=2,<3` from Ansible Galaxy.
- According to the commit rationale, those downloads used external Internet access dozens of times daily; 4 of 254 synchronizations failed and consequently failed the following job.
- The collections are now baked into `registry.youdo.sg/youdo/base-images/awx-ee:24.6.1` under `/usr/share/ansible/collections`. The versions recorded as checked in the production AWX pod as UID 1000 are `community.general 10.7.9`, `community.docker 4.8.8`, and `community.windows 2.4.0`.
- Therefore AWX users, including newly onboarded employees who launch existing templates, should not need a separate collection-installation step. Project synchronization is less dependent on Galaxy availability.

## Onboarding/local-development caveat

- A plain local clone does not provide the AWX execution image and, after this MR, no longer contains a manifest for the three collection dependencies.
- Local playbook runs may fail with missing modules unless the employee uses the same AWX execution image or independently installs compatible collection versions.
- The repository README documents external *roles* via a generic `requirements.yml`, but does not document the AWX execution image or local installation of these *collections*. The remaining `playbooks_old/requirements.yml` is not a replacement.
- Recommended follow-up: add a short contributor/onboarding section that names `awx-ee:24.6.1` as the canonical runtime and either documents container-based local execution or gives a pinned local collection-install command. Avoid restoring `collections/requirements.yml` at the AWX auto-discovery path unless repeated downloads are intentionally re-enabled.

## Useful checks

```bash
git show c69876db
git merge-base --is-ancestor c69876db origin/master
git grep -n 'community\.general\|community\.docker\|community\.windows' origin/master
```

## Related

- Local Ansible access to Vault: `local-vault-ansible-access.md` (same directory).
