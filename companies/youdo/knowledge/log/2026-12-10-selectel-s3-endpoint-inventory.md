---
system: selectel
status: verified
checked: 2026-12-10
tags: [s3, vault, nomad]
---
# S3 endpoint inventory across local repositories

## Summary

- The user reported releasing the chat-content endpoint fix on 2026-12-10. Local commit `e4b2d1e589ab` sets `s3.ru-1.storage.selcloud.ru` for both components. The locally cached default ref `88ac9e1` predates the fix. Production release status is based on the user's confirmation.
- Three other application repositories still specify `https://s3.storage.selcloud.ru` in their checked-out production templates: MiniSape, youdo.content and youdo-call-masking. The separate IIS deployment template for Content has the same address.
- Six B2B deployment configurations use the same Vault field, `secret/resources/ceph-s3/business` → `SERVICE_URL`. Its resolved value is outside this repository inventory.

## Scope and method

Inspected 176 local checkout directories under `~/git`, including two linked worktrees and one checkout without a resolvable HEAD. Compared S3-related matches with 134 differing cached default refs. Searched for endpoint hostnames, SDKs, CLI commands, bindings, bucket settings and Vault references. Followed hits to application consumers, Nomad and Helm templates, CI jobs and backup workflows. Git remotes, Vault values, deployed runtime settings and live CI variables were outside this check. Direct downloads from Selectel object storage are labeled as such. Download-only build dependencies and libraries with no service deployment are outside the service table.

Source paths below are relative to `~/git` and refer to the working tree unless marked as a cached ref.

## Application and data workloads

| Service | S3 endpoint or reference | Repository source |
| --- | --- | --- |
| chat-content-uploader, chat-content-downloader | Prod `s3.ru-1.storage.selcloud.ru`. Nomad test Vault `secret/dotnet/chat-content` → `S3ENDPOINT`. Kubernetes dev Vault `dev/projects/chat-content` → `S3ENDPOINT`. Separate staging template `http://s3.service.spb2.consul:7480`. | `chat-content/devops/production.hcl:80,178`, `devops/test.hcl:38–42,98–102`, `devops/dev.yml:10–15`, `staging-uploader.nomad:26` |
| MiniSape | Prod `https://s3.storage.selcloud.ru`. Test overlays `https://storage.yandexcloud.net`. | `MiniSape/devops/production.hcl:90,237,355`, `devops/config.yml:53,88,123` |
| youdo-content | Prod `https://s3.storage.selcloud.ru`. Staging Vault `secret/dotnet/youdo-content/<instance>` → `aws_service_url`. Local launch profile uses `http://s3.service.selectel.consul:7480`. | `youdo.content/devops/production.hcl:147`, `devops/staging.nomad:172–173`, `src/YouDo.Content.Api/Properties/launchSettings.json:40`, `automation/ansible/deploy/iis/deploy_content.yml:24` |
| youdo-call-masking web and worker | Prod and application defaults `https://s3.storage.selcloud.ru`. | `youdo-call-masking/devops/production.hcl:120,250` |
| youdo-business | Prod Vault `secret/resources/ceph-s3/business` → `SERVICE_URL`. Dev and test `https://storage.yandexcloud.net`. | `youdo.business/devops/production.hcl:176–182`, `devops/dev.yml:61`, `automation-test-yandex/playbooks/deploy/docker/files/nomad_youdo-business/youdo-business.j2:290` |
| youdo-business-doc-generator | Prod Vault `secret/resources/ceph-s3/business` → `SERVICE_URL`. Dev and test `https://storage.yandexcloud.net`. | `youdo-business-doc-generator/devops/production.hcl:84–89`, `devops/dev.yml:21`, `devops/test.hcl:79` |
| youdo-business-tickets | Prod Vault `secret/resources/ceph-s3/business` → `SERVICE_URL`. Application default `https://storage.yandexcloud.net`. | `youdo-business-tickets/devops/production.hcl:97–102`, `src/YouDo.Business.Tickets.Api/appsettings.json:52` |
| youdo-business-tochka-proxy | Prod Vault `secret/resources/ceph-s3/business` → `SERVICE_URL`. Dev Vault `dev/s3` → `S3Url`. Test overlays `https://storage.yandexcloud.net`. Application default `http://s3.service.spb2.consul:7480`. | `youdo-business-tochka-proxy/devops/production.hcl:104–109,241–246`, `devops/dev.yml:97–101`, `devops/config.yml:90`, `src/YouDo.Business.Tochka.Web.Proxy/appsettings.json:47` |
| youdo-business-sber-proxy | Prod worker is passed Vault `secret/resources/ceph-s3/business` → `SERVICE_URL`. Direct use by the worker was not established from the checkout. | `youdo-business-sber-proxy/devops/production.hcl:220–225` |
| youdo.business.landings | Prod Vault `secret/resources/ceph-s3/business` → `SERVICE_URL`. Application default `https://storage.yandexcloud.net`. | `youdo.business.landings/devops/production.hcl:138–144`, `backend/Youdo.Business.Landings/Youdo.Business.Landings.Web/appsettings.json:29` |
| ai-qa | Dev artifact store `https://storage.yandexcloud.net`. | `ai-qa/devops/dev.yml:102–103` |
| extraform | Nomad Vault `secret/ds/extraform/s3` → `endpoint_url` via `AWS_ENDPOINT_URL`. Luigi template also specifies `https://storage.yandexcloud.net`. | `extraform/deployments/appmetrica.nomad:84–87`, `deployments/eventum.nomad:95–98`, `deployments/yametrica.nomad:84–87`, `deployments/appmetrica-installs.nomad:84–87`, `configs/luigi.tpl.cfg:28` |
| moderation-bert | Prod, staging and dev `https://s3.ru-1.storage.selcloud.ru`. | `moderation-bert/deployments/production.nomad:117`, `deployments/staging.nomad:145`, `devops/dev.yml:7` |
| recommended-tasks-generator and train | `https://s3.ru-1.storage.selcloud.ru`. | `recommended-tasks-generator/deployments/generator.nomad:115`, `deployments/train.nomad:142` |
| rowers-ranker, including pipeline | `https://s3.ru-1.storage.selcloud.ru` through `FEAST_S3_ENDPOINT_URL`. | `rowers-ranker/deployments/production.nomad:62`, `deployments/staging.nomad:62`, `deployments/pipeline.nomad:75` |
| subcategory-predictor | `https://62c74d78-8cc7-449b-a121-aebd71f80e3c.selstorage.ru`, public model artifacts downloaded over HTTPS. | `subcategory-predictor/production.nomad:50–54`, `devops/dev.yml:65` |

## Infrastructure, backups and delivery

| Service or workflow | S3 endpoint or reference | Repository source |
| --- | --- | --- |
| Loki | Prod `https://s3.gis-1.storage.selcloud.ru`. Dev and test `https://storage.yandexcloud.net`. | `infra-tf/prod/config/loki-values.yaml:89`, `dev/config/loki-values.yaml:88`, `terraform/production/configs/loki.yml:92`, `terraform/vk-test/configs/loki.yml:91` |
| Tempo | Prod `s3.gis-1.storage.selcloud.ru`. Dev and test `storage.yandexcloud.net`. | `infra-tf/prod/config/tempo-values.yaml:74`, `dev/config/tempo-values.yaml:72`, `terraform/production/jobs/tempo.hcl:130` |
| Mimir | Vault `secret/resources/mimir` → `endpoint` in prod and dev. | `infra-tf/prod/mimir.tf:17–18`, `dev/mimir.tf:39–40`, `prod/config/mimir-values.yaml:40,47`, `terraform/modules/mimir/templates/mimir.yaml.tpl:62–64` |
| Sentry | Prod `https://s3.gis-1.storage.selcloud.ru`. | `infra-tf/prod/config/sentry-values-v32.yaml:472` |
| GitLab Runner cache | Prod Docker and Kubernetes dev runner `storage.yandexcloud.net`. Office macOS runner entry `s3.amazonaws.com`. | `automation-services/inventories/prod_selectel/host_vars/gitlab-docker-runner-01.yml:24`, `infra-tf/dev/config/gitlab-runner-values.yaml:42`, `automation-services/inventories/office/group_vars/gitlab-runners-macos.yml:57` |
| Nginx static upstreams and S3 bucket automation | Selectel inventory `http://s3.service.consul:7480` and `https://storage.yandexcloud.net`. VK and Yandex test static upstreams `https://storage.yandexcloud.net`. Older static switch playbooks use `http://s3.service.selectel.consul:7480` and `http://s3sata.service.selectel.consul:7480`. | `automation-services/inventories/prod_selectel/group_vars/all:142–149,196`, `inventories/vkcloud/group_vars/balancers_test:94–109`, `automation/ansible/deploy/awx_switch_static_selectel.yml:33`, `switch_static_selectel.yml:19` |
| Airflow `backup_chat_content` | Airflow connections `s3selectel_chat_content` and `yandex_s3_content`, field `extra.endpoint_url`. | `dags_adm/dags/backup_chat_content.py:16–17,56–63` |
| Airflow `backup_content`, `backup_userscontent` | Airflow connections `s3selectel_content` and `yandex_s3_content`, field `extra.endpoint_url`. | `dags_adm/dags/backup_content.py:16–18,58–65`, `dags/backup_userscontent.py:16–17,56–63` |
| Airflow `backup_minisape_s3` | Airflow connections `s3selectel_content` and `yandex_s3_c2c_prod`, field `extra.endpoint_url`. | `dags_adm/dags/backup_minisape_s3.py:16–17,20–27` |
| Airflow `backup_business_s3` | Airflow connections `s3selectel_content` and `yandex_s3_b2b_prod`, field `extra.endpoint_url`. | `dags_adm/dags/backup_business_s3.py:16–18,21–28` |
| Airflow backups of GitLab, Selectel Cloud, VM images, PostgreSQL, MSSQL and Mailer | `https://storage.yandexcloud.net`. Mailer backup is visible on the cached default ref. | `dags_adm/dags/backup_gitlab.py:120`, `dags/backup_selectel_cloud.py:630`, `dags/convert_and_sync_vms.py:97`, `dba/airflow_dags/backup_postgres_job.py:219`, `airflow_dags/backups_mssql.py:153`, `dags_adm:origin/master:dags/backup_youdo_mailer.py:156` |
| Airflow `awsync_userscontent` | Servers.ru object storage mentioned in the DAG. An external host script supplies the endpoint, which is not present in the checkout. | `dags_adm/dags/awsync_userscontent.py:41–46` |
| Legacy host backup scripts | `aws s3` and `s3://` targets. The effective AWS CLI endpoint is not specified in the scripts. | `automation/ansible/roles/backups/files/scripts/sync_db_backups_to_s3.sh:33–39`, `sync_vms_backups_to_s3.sh:20–26` |
| Shared GitLab CI artifact and autotest templates | Legacy artifacts `http://s3.service.consul:7480`. V3 autotest reports `https://storage.yandexcloud.net`. Individual pipelines can override these defaults. | `gitlab-ci-templates/partials/.artifact-s3.yml:5`, `partials/.autotests-dind.yml:102`, `v3/.autotests.yml:28`, `v3/.autotests-ui.yml:28` |
| `youdo`, `youdo.static`, `youdo.moderation`, `youdo-core-frontend-tools`, `jivo-macros-extension`, `mstatic-ios`, `youdo-android-testing`, `youdo-ios-testing` CI jobs | `https://storage.yandexcloud.net`. | Respective `.gitlab-ci.yml`: `409`, `269`, `287`, `119`, `60`, `14`, `229`, `163` |
| `mstatic-android` CI | `https://storage.yandexcloud.net` and `http://s3.service.selectel.consul:7480`. | `mstatic-android/.gitlab-ci.yml:14,24` |
| `youdo.orderstatus` CI | `https://storage.yandexcloud.net`, `http://s3.service.selectel.consul:7480`, and older test destination `http://s3.service.spb2.consul:7480`. | `youdo.orderstatus/.gitlab-ci.yml:149,170,191` |

## Status and risks

Inventory verified against the repository snapshot on 2026-12-10. Deployment state, values behind Vault and Airflow references, and S3 access were not verified. The old Selectel endpoint returned no A or AAAA records during the same day's incident checks from Nomad and Selectel authoritative DNS. This inventory does not select a replacement pool for any other bucket.
