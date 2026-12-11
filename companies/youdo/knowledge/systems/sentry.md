---
system: sentry
status: verified
checked: 2026-12-01
tags: [sentry, k8s, mks-infra, infra-tf]
---
# Sentry (sentry.youdo.com)

## Factual recheck (2026-12-01)

Read `deploy/sentry-web` in `admin@mks-infra`, namespace `sentry`: chart `sentry-33.8.0`, image `ghcr.io/getsentry/sentry:26.8.0`, one Ready replica. The live `sentry-sentry` ConfigMap sets `SENTRY_OPTIONS['filestore.backend'] = "s3"`, matching the desired values in `infra-tf/master` at `ec05f3e`. Storage I/O and sourcemap uploads remain covered by their dated functional evidence.

## Staleness review (2026-11-04)

Local `infra-tf` commit `f57349d` contains the Sentry configuration change from `99b235c` (2026-10-06): `prod/sentry.tf` requests chart `33.8.0` with the source comment `AppVersion 26.8.0`, while `prod/config/sentry-values.yaml` retains S3 filestore. These files have no local uncommitted changes. The [October 2 filestore incident](../log/2026-10-02-sentry-business-frontend-sourcemaps-blockers.md) remains the last runtime evidence reviewed here. No fresh Helm revision, deployed application version, pipeline, storage health, or sourcemap upload was checked; the original runtime `checked` date is retained.

## Summary
Self-hosted Sentry 26.8.0 runs in k8s cluster `mks-infra`, namespace `sentry`, with Helm chart `33.8.0`. Terraform `infra-tf/prod/sentry.tf` at `ec05f3e` loads `prod/config/sentry-values-v32.yaml`. Filestore is Selectel S3 bucket `youdo-sentry` since 2026-10-02 (Helm revision 48, `infra-tf!175`). The old Yandex VM `sentry-prod01` was deleted 2026-09-17 and is unrelated.

## Access
- kubectl context `admin@mks-infra`; this workstation's default current-context is `yc-kube-test-temp`, so local `terraform plan` in `infra-tf/prod` needs `-var kubeconfig_path=<minified admin@mks-infra kubeconfig>`. CI job `plan:prod` in `sysadmins/infra-tf` runs plans.
- Terraform state: Consul `consul.service.selectel.consul:8500`, path `terraform/selectel-k8s-infra`, token `CONSUL_HTTP_TOKEN` in `current/.env`.
- Vault UI `vault.service.selectel.consul:8200`; k8s auth mount `kubernetes-infra`, role `resources` (bound SA names `*`, namespaces `*`; not in terraform).
- Postgres: pod `sentry-sentry-postgresql-0`, db `sentry`, user `postgres`, password in pod env `POSTGRES_PASSWORD`.

## Filestore
- `filestore.backend: s3`, bucket `youdo-sentry`, endpoint `https://s3.gis-1.storage.selcloud.ru`, region `gis-1`, `addressing_style: path`.
- Keys: `VaultStaticSecret` `sentry-s3-secrets` (kv-v1 `secret/resources/s3selectel`, keys `aws_access_key_id`/`aws_secret_access_key`, shared with Loki/Tempo) via `VaultAuth` `sentry/resources`; chart injects `S3_ACCESS_KEY_ID`/`S3_SECRET_ACCESS_KEY` into all Sentry pods.
- Why not filesystem: chart mounts the filesystem PVC only into web unless `persistentWorkers: true`; worker got `emptyDir`, so `assemble_artifacts` (sourcemaps, debug files) always failed. Only RWO cinder classes exist (`fast.ru-2`, `fast.ru-2c`).
- Read-only S3 check: `kubectl --context admin@mks-infra -n sentry exec deploy/sentry-worker -- sentry exec -c "from sentry.models.files.utils import get_storage; s=get_storage(); print(s.bucket_name, s.exists('x'))"`.

## Upgrade behaviour
- `helm_release` upgrade stays `pending-upgrade` for 10+ min while post-upgrade hook `sentry-kafka-provisioning` runs `kafka-topics.sh --create --if-not-exists` for 106 topics sequentially (one JVM each). Normal.
- A change in `config.yml` restarts nearly every Sentry pod (checksum annotation); expect a transient wave of Pending/ContainerCreating after the hook.
- `sentry-worker` logs rotate within hours; reproduce a problem and read logs right away.

On December 3 the web deployment ran Sentry 26.8.0. [SAML login failure and URL configuration](../log/2026-12-03-sentry-saml-login-url-prefix.md).

On December 7 the web and taskworker runtimes returned an empty `system.url-prefix`. The resulting relative URLs failed n8n webhook validation before delivery to `errors-ydb`. [Loop delivery failure](../log/2026-12-03-sentry-saml-login-url-prefix.md#loop-alert-delivery-failure).

## Projects
- `sentry/business-frontend` (id 45): LK UL frontend; sourcemaps uploaded as artifact bundles by `@sentry/vite-plugin` in job `build-business-web` of the `youdo.business` master pipeline, CI var `SENTRY_AUTH_TOKEN` (protected, masked, org token). Working since pipeline `140035` (2026-10-02). See [log](../log/2026-10-02-sentry-business-frontend-sourcemaps-blockers.md).

On December 3, 2026, five ssr-node issues accounted for 202 notifications in the test infrastructure channel over ten days. [Channel analysis](../log/2026-12-03-zabbix-alert-infra-test-noise.md). The December 3 change set the ssr-node project option to errors-c2c. A December 11 delivery established that the published n8n workflow explicitly routes ssr-node to alert-infra-test. [Routing verification](../log/2026-12-03-zabbix-alert-infra-test-noise.md#sentry-post-routed-by-n8n-2026-12-11).

## VK test integration inventory

On December 4, 2026, the VK test instance had 51 active projects. None had a project-level Slack webhook. The organization Slack integration YouDo (id 1) was selected by two enabled issue rules (15 and 16) on youdosocket, both targeting `#zabbix-test`. No enabled issue rule explicitly selected the separate Loop Direct Test app and no metric alert action referenced either integration. This is configuration evidence only.
