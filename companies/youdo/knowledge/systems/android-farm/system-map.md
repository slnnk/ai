---
system: android-farm
status: verified
checked: 2026-11-12
tags: [android, appium, selenium-grid, adb, emulator, zabbix, loki, alloy, ansible, system-map]
---
# YouDo Android: system map

## Summary

The November 12 backlog review records QA ownership, the stopped-emulator constraint and the cancelled preparation proposal. Physical device counts and addresses retain their observation dates.

- DNS updated with user approval on 2026-10-12: `M-K0056`/`.30` (`enp1s0`), `M-K0057`/`.31` and `M-K0058`/`.32` (`eno1`) now use `172.28.0.200`. Saved in Netplan with DHCP DNS disabled and applied through resolvectl without network restart. Default GitLab/Loki resolution and GitLab HTTPS HTTP 200 verified on all three; `.local` routing domains retained. See [change and evidence](../../log/2026-10-12-android-farm-dns-172-28-0-200.md).
- What: map of YouDo Android delivery (build, store publish) and the Kazan office Android/Appium autotest farm (`192.168.30.0/24`); CI/CD detail in `~/ai/current/knowledge/systems/android-farm/ci-cd.md`.
- Repos under `/home/slnnk/git`: `android-youdo4`, `gradle`, `fastlane-docker`, `youdo-android-testing`, `automation-services` (role `roles/adb_devices`), `android-docker-image`, `android-exporter`, `mstatic-android`.
- Build: GitLab runner tag `gitlab-runner-android-dind01-runner` (`172.28.0.175`; live `concurrent=6` on 2026-09-16, earlier recorded 3); Google, Huawei, RuStore variants; test APK to Nexus `raw-private` under `android/`.
- Tests: runner -> Selenium Grid hub `M-K0056` (`192.168.30.30:4444`) -> Appium 1.22.3 nodes (ports 15001-15004) on `M-K0057`/`M-K0058` -> ADB -> emulators and devices; selected by `STAND` and `SUITE`.
- Monitoring: Zabbix group `Selenium` (Enabled hosts) is the current scope for `android-dig`; Agent 2 on `10050` via NAT `192.168.30.1`; token `ZABBIX_PROD_TOKEN` in `~/ai/current/.env`.
- Loki (2026-09-30): Loki moved to the dev cluster; `loki-read`/`loki-write.yandex-test.youdo.local` are retired (user, 2026-09-30). Read = `http://loki.dev.youdo.corp` (`/loki/api/v1/labels` 200; used by `android-dig` since 2026-09-08). Push in `automation-services` `origin/master` = `http://loki.dev.youdo.corp/loki/api/v1/push` (`inventories/office/group_vars/all.yml`, commit `0929e6c1`, 2026-09-11; endpoint answers GET with 405, so the route exists); role default is still `loki.infra.youdo.corp`. Whether the farm hosts run this config is unverified.
- State: farm verified 2026-08-13; Zabbix/Hub/Grid (8 slots healthy) and Loki-read checks 2026-08-20; SSH checks 2026-09-08; `M-K0058` `Nexus_5X_1` AVD recreated 2026-08-14.
- Known problems: unmanaged DNS drop-in `local-domain.conf` on farm hosts; CI preparation masks errors with `|| true` (unused `adb_pkg.sh` restoration superseded2026-11-12); Appium 1.22.3 old for Android 16; overlays; credential-bearing report URLs, anonymous Nexus `raw-private`, plaintext runner variables; mutable image tags; DevOps-833closed/merged (verified2026-11-12), separate release-control suggestions remain optional.
- Where to read: section names below; `Monitoring` includes `Dynamic Android-dig inventory` and `Alloy/Loki delivery incident`.
- RESOLVED 2026-10-01: farm logs were missing in Loki 2026-09-14..2026-10-01 because the Kazan router `Gate_K` (`192.168.30.1`) DNATed client DNS for `youdo.corp`/`youdo.test`/`youdo.local`/`consul` to decommissioned Moscow srv0 `192.168.60.10`. The DNAT rules and static entries were disabled; the router now answers from upstream `10.16.20.3`, and `M-K0057`/`M-K0058` streams arrive in Loki. See log `2026-10-01-android-farm-kazan-gate-k-dns-forward-to-decommissioned-srv0.md`. SSH addresses: use the inventory (`.31`/`.32`), not `.147`/`.148`.

- Last checked: 2026-10-12 (DNS change; sections carry own dates)
- Scope: infrastructure-first overview of application delivery, CI/CD, UI autotests, and the office Android/Appium farm.
- Evidence: local Git worktrees and notes under `~/ai/current/knowledge/log`.
- Detailed CI/CD map: `~/ai/current/knowledge/systems/android-farm/ci-cd.md`.

## Repositories and responsibilities

- `/home/slnnk/git/android-youdo4` (`team-youdo-android/android-youdo4`) — main Android application and product pipeline. Large modular Kotlin/Gradle project with `youdoapp` launcher and Google, Huawei, and RuStore variants. Current checkout at the time of inspection: `develop` (branch is not permanent metadata).
- `/home/slnnk/git/gradle` (`sysadmins/devops-tools/gradle`) — internal Gradle/Android SDK build image; Android product CI uses registry tag `18`, autotest CI uses tag `12`.
- `/home/slnnk/git/fastlane-docker` (`sysadmins/devops-tools/mobile/fastlane-docker`) — containerized Fastlane lanes and plugins used by Android CI to publish to Google Play, Huawei AppGallery, and RuStore.
- `/home/slnnk/git/youdo-android-testing` (`youdo/Test/youdo-android-testing`) — Java 11, TestNG, Selenium 3, Appium Java client UI/API test project. CI chooses TestNG XML suites and runs against Selenium/Grid and Appium nodes.
- `/home/slnnk/git/automation-services` (`sysadmins/automation-services`) — Ansible roles/inventory for Android SDK, Android Studio, AVDs, ADB preparation, Appium systemd units, and certificate preparation.
- `/home/slnnk/git/android-docker-image` (`sysadmins/devops-tools/mobile/android-docker-image`) — Android Selenium image build based on Aerokube images; README records an Android 13 image workflow.
- `/home/slnnk/git/android-exporter` (`sysadmins/devops-tools/mobile/android-exporter`) — Prometheus exporter polling ADB devices; currently documents CPU and battery collectors, with RAM collector as TODO.
- `/home/slnnk/git/mstatic-android` (`team-youdo-android/mobile-static`) — Android static assets synchronized to Yandex Object Storage for test and Selectel S3-compatible storage for production.

## Application build and artifact route

- Application compile/target SDK is 36 and minimum SDK is 23 in `android-youdo4/buildSrc/src/main/kotlin/Dependencies.kt` as checked on 2026-08-13.
- GitLab CI runs on tag `gitlab-runner-android-dind01-runner` using an internal Gradle image.
- The dedicated privileged Docker runner is defined in `automation-services` as `gitlab-runner-android-dind01.youdo.corp` / `172.28.0.175` in the Selectel production inventory; concurrency was recorded as 3 at first inspection, but the live runner `config.toml` showed `concurrent=6` on 2026-09-16 (see `gitlab-ci/android-youdo4-dynamic-runner.md`); cache is stored in Yandex Object Storage.
- Feature builds produce a beta APK. Staging/regression builds produce beta/release APK and release AAB variants for Google, Huawei, and RuStore.
- CI can upload build artifacts to BrowserStack. Manual regression store jobs use `fastlane-docker:0.0.9`; local branch `DevOps-833-fix-hotfix` updates hotfix store jobs to the same version and adds the missing RuStore APK producer artifact, pending merge and pipeline verification.
- Test APK and version metadata are published to Nexus `raw-private` under the `android/` path; Android autotest CI downloads them by logical test job ID.
- Full route, image build rules, store lanes, runners, variables, and confirmed pipeline gaps are documented in `ci-cd.md`.

## Test execution route

- Final real-job review2026-11-12: job3285160 finished November9 22:21MSK with469tests/384passed/76failed/9skipped; Gradle test failure, successful report/artifact delivery. Earlier UnicodeIME/session/systemPort/proxy chain not confirmed over complete trace and monitoring window. Request-retry timeouts and oversubscription causality remain unclassified. [Final evidence](../../log/2026-11-12-android-farm-dig-job-3285160.md).

- Recovery verified2026-11-09 18:57MSK: Xiaomi `x4pf5l5haegykni7` on M-K0058:15003 returned to Grid after reboot and3UnicodeIME-enabled serial cycles without Settings reinstall. All7registered slotsidle, queue0 at check. [Recovery evidence](../../log/2026-11-09-android-farm-devops-912-xiaomi-recovered.md).

`GitLab test runner -> Selenium Grid hub 192.168.30.30:4444 -> Appium node on farm host -> ADB -> emulator or physical device`

- Tests run from `/home/slnnk/git/youdo-android-testing`; environments are selected by `STAND` (currently test through test17 in CI), suites by `SUITE`, and two logical jobs select separate Selenium/Appium pools.
- The framework is Java 11 + Gradle + TestNG 7.7.1 + Selenium 3.141.59 + Appium Java client 7.6.0, with shared internal `autotest-core` and `youdo-api-testing` artifacts from Nexus.
- CI restarts emulator services and invokes `/opt/adb/adb.sh` plus package cleanup on Appium hosts before running tests.
- Verified2026-11-09, DevOps-912: live `/opt/adb/adb.sh` on M-K0057/M-K0058 now preserves `io.appium.settings`; normal cleanup still removes UiAutomator2 helpers and the deployed test APK. Matching Ansible template published as [MR1390](https://gitlab.youdo.sg/sysadmins/automation-services/-/merge_requests/1390), commit8dbbec31, user-merged6d467c2e on2026-11-09; MRpipeline142579skipped. Settings uninstall/reinstall reproducibly breaks Xiaomi UnicodeIME; preserving the helper avoids this verified trigger but does not repair existing IME state or resolve broader session failures. [Change and backups](../../log/2026-11-09-android-farm-devops-912-preserve-appium-settings.md).
- Reports and artifacts are uploaded under report/job IDs. The investigated report path used `reports.youdo.com` and a Yandex Object Storage mirror.
- Static suite audit dated 2026-08-12 found 577 active application-regression tests. `MindBoxTestSuite` had zero active tests and the configured `InfoMessagesTestSuite` XML/class was absent.

## Farm map (last live verification 2026-08-13)

- Network placement: subnet `192.168.30.0/24` is the office network in Kazan. The Grid hub and farm hosts listed below are therefore located in the Kazan office.
- Hub: `M-K0056` / `192.168.30.30:4444`.
- M-K0058 / `192.168.30.147`: Android 10 emulator, TECNO CM7 Android 16, Samsung A12 Android 11, Redmi Note 13 Pro Android 13.
- M-K0057 / `192.168.30.148`: two Android 10 emulators, Redmi Note 14 Pro Android 14, Samsung A55 Android 14.
- An extra USB device `GHKBB23B15002735` on M-K0057 is explicitly outside the Appium farm scope.
- Appium on the inspected hosts is 1.22.3 with UiAutomator2 driver 1.70.1. Nodes are systemd units, generally using Appium ports 15001-15004 and separate UiAutomator2 `systemPort` values.
- M-K0058 has an Ansible-managed API 29 Google Play x86 AVD (`Nexus_5X_1`, emulator-5554), Android SDK under `/root/Android/Sdk`, and Appium on port 15001/systemPort 15901.
- On 2026-08-14 the previous manually created `Nexus_5X_1` on M-K0058 was stopped and deleted, then recreated by `roles/adb_devices` from the canonical Nexus template archive. The role download passed its pinned checksum, the fresh AVD booted as Android 10/API 29 with ADB state `device` and `sys.boot_completed=1`; `emulator_1.service` and `phone_emulator_1.service` were active/enabled and Appium listened on TCP 15001. The emulator definition is enabled in `inventories/office/host_vars/M-K0058.yml`.

## Monitoring (last live verification 2026-08-13; Hub, Grid and Loki checks 2026-08-20)

- Prod panel/API: `http://zabbix-selectel.youdo.local`; access token is stored only as `ZABBIX_PROD_TOKEN` in `~/ai/current/.env`.
- `M-K0056`, `M-K0057`, and `M-K0058` are monitored by Zabbix Agent 2 on TCP `10050`. Device hosts have templates `YouDo OS Linux template` and `ADB Devices Monitoring`; the Selenium hub currently has only `YouDo OS Linux template`.
- Zabbix reaches hosts in Kazan through NAT and is observed by agents as `192.168.30.1`. The Android-farm group therefore adds this address to the passive `Server=` allowlist in `automation-services/inventories/office/group_vars/adb_devices.yml`.
- Verified end-to-end on M-K0058: agent interface `available=1`, first OS value received, and local ADB discovery returns TECNO, Samsung A12, and Redmi Note 13 Pro. Discovery runs every 30 minutes; device status prototypes run every 2 minutes after discovery.
- Verified end-to-end on M-K0057: agent interface `available=1`, 61 enabled items already have values, and ADB device-status values are arriving. Out-of-scope USB device `GHKBB23B15002735` is explicitly filtered by `roles/zabbix-agent2/files/adb_devices/adb_devices.sh`; verified discovery output contains only farm serials `5b2d4fe2` and `RZCY20AXJHN` even while the excluded device is present as `unauthorized` in raw ADB output.
- Verified end-to-end on Selenium hub M-K0056: Zabbix host `M-K0056-selenium-hub`, interface `192.168.30.30:10050`, `available=1`, OS values arriving. The NAT source `192.168.30.1` is allowed for this inventory group by `automation-services/inventories/office/group_vars/selenium_hub.yml`. There is no Selenium/Grid-specific Zabbix template yet. Active-check connections from the hub to `172.24.0.107:10051` time out, while the configured passive checks work.
- Inventory-driven Hub HTTP check verified on 2026-08-20: `~/ai/current/skills/android-dig/scripts/selenium_hub.py` selected the unique Enabled Zabbix visible name ending in `-selenium-hub`, derived `192.168.30.30` from its main agent interface, and received HTTP 200 from `/wd/hub/status` in 98.4 ms. The current service identified itself as Selenium 3.141.59 and returned `ready=true` / `Hub has capacity`. This is point-in-time status only and does not prove historical job health or Grid-to-Appium reachability.
- The same Hub checker now inventories Selenium 3 registrations through `/grid/console`, confirms each with `/grid/api/proxy`, reads aggregate slots from `/grid/api/hub`, and performs direct Appium status checks only when the proxy IP matches a current Enabled Zabbix host. Live snapshot at 2026-08-20 16:38:20 UTC contained 8 registered/idle/ready Appium 1.22.3 proxies: M-K0057 `.31` ports 15001–15004 mapped to `emulator-5554`, `emulator-5556`, `RZCY20AXJHN`, and `5b2d4fe2`; M-K0058 `.32` ports 15001–15004 mapped to `emulator-5554`, `15888255AE004773`, `x4pf5l5haegykni7`, and `RZ8R71ZRK8H`. Hub totals were 8 free of 8. This is a dated dynamic registration snapshot, not a permanent device assignment guarantee.
- A second snapshot at 2026-08-20 16:40:36 UTC caught all 8 slots busy during an active run. All proxy and Appium checks still passed. Selenium 3 returned raw `ready=false` solely because `free=0`; the checker records the operational state as `saturated`, preserving the distinction between healthy full utilization and a Hub outage.

### Dynamic Android-dig inventory (verified 2026-08-20)

- The authoritative current machine scope for Android infrastructure diagnostics is the exact Zabbix host group `Selenium`, restricted to hosts with Zabbix host status `Enabled` (`status=0`). Nodes can change; static notes and old farm lists must not be used to construct the current scope.
- Read-only collector: `~/ai/current/skills/android-dig/scripts/zabbix_hosts.py --group Selenium --pretty`.
- The live snapshot returned groupid `61` and Enabled technical hosts `M-K0056`, `M-K0057`, and `M-K0058`; all three main agent interfaces reported `available=1`, and none was in maintenance.
- Zabbix monitoring-interface IPs were `192.168.30.30`, `192.168.30.31`, and `192.168.30.32`. The M-K0057/M-K0058 values differ from the historical Appium/SSH addresses `192.168.30.148`/`.147`. Use the Zabbix technical hostname as the cross-source join key and treat monitoring, Appium, SSH, and NAT IPs as source-specific attributes.

### Alloy/Loki delivery incident (2026-08-20)

- Endpoint roles (reachability of all unverified except as dated below): push `http://loki.infra.youdo.corp/loki/api/v1/push` (deployed by the role default, failing from the office on 2026-08-20); push `http://loki-write.yandex-test.youdo.local/loki/api/v1/push` (repo change 2026-08-20, undeployed proposal); read `http://loki.dev.youdo.corp` (current, 2026-09-08); read `http://loki-read.yandex-test.youdo.local` (older, worked 2026-08-20). The bullets below run oldest incident material after the read-side ones; dates in each bullet apply. (superseded 2026-09-30: Loki moved to `loki.dev.youdo.corp` for read and push, the `yandex-test` hostnames are retired; see Summary.)
- Current Loki read endpoint for `android-dig`: `http://loki.dev.youdo.corp` (user-provided update on 2026-09-08; reachability was not checked during this configuration-only change).
- Later read-side verification on 2026-08-20 through `http://loki-read.yandex-test.youdo.local` found current `integrations/journal` operational streams for all three Enabled Selenium hosts M-K0056, M-K0057, and M-K0058, with samples close to both boundaries of a 15-minute query window. This proves current ingestion was available at that check; it does not by itself identify which write endpoint/configuration restored delivery.
- Read-only collector: `~/ai/current/skills/android-dig/scripts/loki_logs.py`. Canonical selector label is `instance`; confirmed stream labels include `job`, `service_name`, `unit`, and `filename`. The collector excludes the Falco `integrations/security` stream from operational-health evidence.
- Historical retention/coverage is incomplete: for GitLab job 3066275's 2026-08-14 correlation window, M-K0056/M-K0057 had no `instance` value and M-K0058 exposed only its Falco stream. Never interpret such empty operational results as host health.

- `automation-services/adb_devices.yml` applies the `alloy` role to `M-K0057` and `M-K0058`. With no office-specific `alloy_services`, the role default `common` deploys the base journald collector plus the always-deployed security collector. The configured push URL is `http://loki.infra.youdo.corp/loki/api/v1/push`.
- Live verification on `M-K0057`: Alloy is enabled and active, `/etc/default/alloy` loads `/etc/alloy/`, and the rendered base config contains the expected journald source and Loki writer. DNS resolves `loki.infra.youdo.corp` to `172.31.2.5`.
- (State at 2026-08-20 incident time; later that day current ingestion was observed, see read-side bullet above.) Delivery is failing at the network layer, not in Alloy configuration. Alloy repeatedly logs `context deadline exceeded` and intermittent `dial tcp 172.31.2.5:80: connect: no route to host`; a direct HTTP readiness request also times out.
- The failure is not host-specific: `M-K0058` through gateway `192.168.30.1` and office server `srv0` through `192.168.60.1` also time out to `172.31.2.5:80`. A Selectel production host (`msk3-balancer02`, `172.24.0.22`) reaches the same endpoint in about 20 ms and receives HTTP 301, confirming the Loki ingress is alive.
- Recovery owner/action: restore office-to-Selectel-Kubernetes connectivity for destination `172.31.2.5:80` (and preferably validate the intended route for `172.31.0.0/16`) on the office gateways/VPN/firewall. Do not override `alloy_loki_address` per Android host unless network design explicitly provides a separate office-reachable Loki endpoint. After recovery, verify `curl http://loki.infra.youdo.corp/ready`, absence of new Alloy send errors, and recent Loki entries with `instance="M-K0057"`.
- Alternative Yandex test endpoint check: `M-K0057` cannot resolve `loki-write.yandex-test.youdo.local` through its configured DNS, so the hostname was not directly usable at that point (superseded 2026-08-20: see DNS incident bullet below, where the `local-domain.conf` drop-in made it resolve). Inside Yandex test it resolves to `10.16.26.55`, `10.16.26.33`, and `10.16.26.50`; direct requests from `M-K0057` to each address with the correct HTTP Host header returned `HTTP 200` and body `ready` in about 42 ms. Routing is therefore available, but office DNS must resolve the `yandex-test.youdo.local` zone before this endpoint can safely be configured. Avoid pinning one dynamic backend address in `/etc/hosts` or Alloy configuration.
- Repository update on 2026-08-20: `automation-services/inventories/office/group_vars/all` now sets `alloy_version: "1.5.1"` and `alloy_loki_address: "http://loki-write.yandex-test.youdo.local/loki/api/v1/push"` for every host in the office inventory. Inventory resolution was verified for both `M-K0057` and `srv0`; the change has not yet been deployed. Rollout remains dependent on office DNS resolving `yandex-test.youdo.local` (superseded 2026-08-20: DNS resolution was fixed later that day, see DNS incident bullet below; no note records a deployment). (superseded 2026-09-11: commit `0929e6c1` points the office inventory to `http://loki.dev.youdo.corp/loki/api/v1/push`.)
- DNS incident and live recovery on 2026-08-20: both `M-K0057` and `M-K0058` used `systemd-resolved` with upstream `192.168.30.1`, but an interface drop-in initially advertised only the route-only domain `~local`. That made `eno1` `DefaultRoute=no`, so ordinary names such as `github.com` failed through `127.0.0.53` with `SERVFAIL` even though direct `dig @192.168.30.1` queries worked. The host-side drop-in `/etc/systemd/network/10-netplan-eno1.network.d/local-domain.conf` now contains `Domains=~local ~.`, which preserves unicast resolution for `.local` and makes the same link the catch-all DNS route. Live checks subsequently resolved `github.com`, `loki-write.yandex-test.youdo.local`, and `loki.infra.youdo.corp` successfully on both hosts. This drop-in is not currently represented in `automation-services`, so it is an unmanaged configuration risk and should be added to an appropriate Ansible role if it is intended to remain.

## Known operational issues and risks

- M-K0057 preparation drift reconfirmed by direct SSH on 2026-09-08: `/opt/adb/adb_pkg.sh` is absent even though the autotest CI invokes it. The failure is currently non-fatal in CI and can leave Appium helper-package state unnormalized. Restore the managed helper or update the CI contract, then make unexpected preparation failures fatal.
- M-K0057 `phone_samsung_galaxy_a55.service` is configured for `RZCY20AXJHN` with fixed `systemPort=15903`; its Selenium 3 node config sets both `maxInstances=1` and `maxSession=1`. During job 3121092 it logged 109 port-busy failures over 11:10:09–11:13:29 MSK. Direct SSH observation at 11:58:52 showed the normal active-session ownership: the ADB server listened on `127.0.0.1:15903`, `adb forward --list` mapped that port from `RZCY20AXJHN` to device port `6790`, and Appium reported the corresponding session. The incident is an overlap between session creation and an existing/tearing-down session on the same device, not a foreign port owner; Historical follow-up superseded2026-11-12: November10A55 recovery passed3/3immediate create/command/quit cycles, every quit released15903, and DevOps-914 was accepted closed. Original September race mechanism remains unproven; no new reproduction remains scheduled. [Recovery and reconciliation](../../log/2026-11-10-android-farm-a55-isolated-check.md#historical-race-backlog-reconciliation--2026-11-12).
- TECNO/HiOS `com.transsion.usf` froze UiAutomator2. On 2026-08-13 it was removed for Android user 0, the device passed direct and Appium smoke tests, and returned to Grid. Factory APK remains available for rollback via `install-existing`; monitor for power/network/thermal side effects.
- MIUI/HyperOS control center can remain over the app; the test helper recognizes only legacy notification-panel IDs. Pre-session foreground/overlay reset needs hardening.
- Some sessions were abandoned without timely `driver.quit()`, leaving stale instrumentation until Appium's 600-second new-command timeout. `/status` alone does not prove UiAutomator2 or session health; watchdog coverage is incomplete.
- Appium 1.22.3 is old, particularly for Android 16. Upgrade should be staged with a canary and Android 10 emulator regression checks.
- Report HTML and Appium capabilities have exposed credential-bearing URLs; do not publish raw session listings/logs. The investigated Yandex report artifacts were `public-read`.
- Nexus `raw-private` was observed anonymously downloadable by known URL. Never upload an unencrypted archive containing the shared ADB private key.
- A key-free canonical AVD archive is published at `raw-private/android/emulator.tar.zst` with a sibling `.sha256`. It contains only `Nexus_5X.avd`; publication was performed directly to the Nexus backend because nginx buffers large PUT bodies on the small root filesystem. Do not route multi-gigabyte uploads through the current nginx path until its client temp storage/buffering is fixed.
- `roles/adb_devices/tasks/android.yml` provisions new managed AVDs from that canonical archive rather than `avdmanager create avd`. Farm hosts download it directly from the internal Nexus backend on port 8081 with a pinned SHA-256, extract one renamed copy per `adb_device_avd_name`, generate the registration `.ini`, and rewrite per-instance identity/RAM/skin settings. Existing `<name>.avd` directories are never overwritten.
- Redmi Note 13 Pro requires MIUI's `USB debugging (Security settings)` for injected Vysor/ADB input; ordinary shell cannot toggle the protected property.
- Android user CA installation is interactive on normal non-root devices: automation pushes certificates and opens the credentials installer, then needs UI confirmation.
- Hotfix publication inconsistency has a prepared fix on `DevOps-833-fix-hotfix`, but remains operationally unverified until merge and a real hotfix pipeline confirms artifact production and manual publication startup.
- Android build/test jobs use version tags rather than immutable image digests; registry tag mutation is a CI reproducibility risk.
- Runner host variables currently contain plaintext access material; values must not be copied to notes. Migrate them to Ansible Vault/approved secret storage and rotate as appropriate.

## Where to inspect and recover

- Farm state: `adb devices -l`, systemd Appium/emulator units, journal for the relevant unit, Grid registration, and a real UiAutomator2 command—not only Appium `/status`.
- Reports: report HTML, per-test logs, screenshots, page source, GitLab artifacts, Appium journal, device logcat, and host kernel journal.
- Infrastructure definition: `automation-services/roles/adb_devices` and `inventories/office/host_vars`.
- Detailed incident/recovery history: `~/ai/current/knowledge/log/2026-08-12-android-farm-appium-147-148.md` and `~/ai/current/knowledge/log/2026-08-04-android-farm-avd-template-transfer.md`.

## Recent role maintenance

- 2026-08-13: `roles/adb_devices/tasks/main.yml` was reduced to ordered imports of `system.yml`, `android.yml`, `appium.yml`, and `vnc.yml`. SDK, Studio, AVD provisioning, emulator units, and the ADB helper are consolidated in `android.yml`; CPU setup is part of `system.yml`. SMS Forwarder and both AVD/Appium smoke-test stages were removed. An isolated `ansible-playbook --syntax-check` for the role passed. The repository-wide `adb_devices.yml` syntax check is currently blocked locally by the absent external `zabbix` role.
- 2026-08-13: After the Ansible update, Android SDK archive download was migrated from a hand-written `curl` command and separate checksum tasks to `ansible.builtin.get_url`; Android Studio PPA management was migrated from `add-apt-repository` commands to `ansible.builtin.apt_repository`; Appium HTTP readiness checks now use `ansible.builtin.uri`. The role no longer installs or invokes `curl`.
- 2026-08-13: SDK and Android Studio tasks were consolidated into `roles/adb_devices/tasks/android.yml`, with separate `android-sdk`/`adb` and `android-studio` tagged blocks. Command-line tools are extracted directly into their versioned SDK directory, removing the previous `stat`, temporary extraction, and `mv` sequence; redundant post-install SDK package listing/assertion was removed.
- 2026-08-13: AVD creation/configuration and the `adb.sh` helper were also consolidated into `android.yml`; `avd.yml`, `avd_config_device.yml`, and `adb_script.yml` were removed. AVD configuration no longer needs a per-emulator task include, and redundant post-creation `stat`/`assert` checks were removed. Input validation for emulator definitions remains. The ADB server is now restarted only when the managed host key pair changes.
- 2026-08-13: Emulator systemd management was consolidated into `android.yml`, and `emulators.yml` plus the broad `emulator-restart` handler were removed. Each changed unit is now restarted individually while unchanged units are only ensured started/enabled. Emulator selection uses block-local variables instead of `set_fact`; the redundant standalone ADB transport wait was removed because the authorization script already waits for `device`. Boot-completion waiting remains.
- 2026-08-13: Appium session smoke tests and the HTTP `/status` readiness check were removed from `tasks/appium.yml`. Appium tasks use block-local present/absent device lists. Unit reload and change-driven restart are handled by `daemon-reload` and `appium-restart`; an explicit `started/enabled` task still restores unchanged but stopped services, and handlers are flushed before the role completes. An Appium npm package change also triggers service restart.
- 2026-08-13: Automatic headless ADB authorization was temporarily disabled: the emulator unit's `ExecStartPost` call is commented and the duplicate direct invocation was removed from `android.yml`. The script remains installed for quick rollback. New/recreated AVDs or a changed host ADB key may remain `unauthorized` until this is restored or authorization is handled another way.
- 2026-08-13: `templates/adb.sh.j2` was documented inline. It prepares connected/authorized devices by locking portrait orientation, disabling/resetting autofill, granting the test application storage/location permissions, and removing Appium helper packages so the next session installs clean copies.
- 2026-08-14: SDK license acceptance and package installation gained local marker checks. A full rerun on M-K0058 had previously timed out after 300 seconds because command-line tools 22.0's deprecated `sdkmanager --licenses` needlessly fetched the Google repository despite installed licenses/packages. The role now skips those network calls when `licenses/android-sdk-license` and the API 29 Google Play x86 `package.xml` already exist; the subsequent full-role run completed with `failed=0`.

## Related log entries

Newest first, all under `~/ai/current/knowledge/log/`:

- `2026-11-09-android-farm-devops-912-grid-parallel-canary.md` —60/60nativeGridcycles at2/4/6workers passed, real concurrency and clean final state verified; real-test/oversubscribed cases untested.

- `2026-11-09-android-farm-devops-912-grid-serial-canary.md` — all7activeAppium restarted;35serialGridcycles/5peractualnode passed with session/port cleanup, concurrency still untested.

- `2026-11-09-android-farm-devops-912-preserve-appium-settings.md` — Settings preserved on both Appium hosts; matching Ansible template publishedMR1390/8dbbec31 and user-merged6d467c2e; backups and checks recorded.

- `2026-09-08-android-farm-android-dig-loki-endpoint.md` — Loki read endpoint for `android-dig` changed to `http://loki.dev.youdo.corp`.
- `2026-09-08-android-farm-android-dig-job-3121092.md` — port `15903` busy race on M-K0057 Samsung A55; missing `adb_pkg.sh`; direct SSH verification.
- `2026-09-07-android-farm-android-dig-job-3120554.md` — no infrastructure failure; TestNG `SAXParseException` on retry suite XML; Loki 404.
- `2026-08-20-android-farm-android-dig-job-3078215.md` — Redmi Note 13 Pro `UnicodeIME` missing; confirmed preparation drift.
- `2026-08-20-android-farm-android-dig-job-3077287.md` — `No route to host` to `.147/.148` Appium addresses.
- `2026-08-20-android-farm-android-dig-job-3066275.md` — first collector pass; Zabbix and Loki correlation.
- `2026-08-20-android-farm-global-skill-android-dig.md` — creation of the `android-dig` skill and its collectors.
- `2026-08-13-android-farm-selenium-hub-zabbix.md` — Zabbix agent on hub M-K0056 behind NAT.
- `2026-08-12-android-farm-appium-147-148.md` — TECNO USF freeze, farm recovery, autofill rollout, `adb.sh` drift.
- `2026-08-12-android-farm-vysor-redmi-note-13-pro-input.md` — MIUI `persist.security.adbinput` blocks injected input.
- `2026-08-12-android-farm-autotests-report-3063278.md` — report 3063278 failure analysis.
- `2026-08-04-android-farm-avd-template-transfer.md` — AVD template transfer M-K0057 -> M-K0058, sparse `userdata-qemu.img`, Nexus archive, Ansible bootstrap.
- `2026-07-22-automation-services-adb-devices-ca-certificates.md` — `roles/adb_devices` CA certificate tasks.

## Samsung A55 live status — 2026-11-10 12:57 MSK

Read-only SSH on inventory-confirmed M-K0057 (`192.168.30.31`) found Samsung A55 `RZCY20AXJHN` physically visible over USB (`usb:1-1`) but ADB `unauthorized`; targeted `get-state` returned `device unauthorized`. `phone_samsung_galaxy_a55.service` is `inactive/dead`, MainPID0, UnitFileState`enabled`, inactive since2026-09-22 16:27:01MSK. Fresh Enabled Selenium inventory and Hub collector at09:57:24UTC confirm7registered/7idle slots,queue0, A55 absent. No restart, authorization reset, device operation or other external change performed. Existing state confirmed; no new follow-up or central TODO change required. All check commands finished; no background operation remains.

## Samsung A55 returned to Grid — 2026-11-10 13:19 MSK

Supersedes the12:57MSK inactive/unauthorized snapshot above. User reported USB authorization recovery after phone-side troubleshooting, then reported starting Appium. Agent read-only verification: `RZCY20AXJHN` ADB state`device`; `phone_samsung_galaxy_a55.service` active/running/MainPID916251. Fresh Enabled inventory and Hub check10:19:02UTC confirm A55 registered at M-K0057 `192.168.30.31:15003`, slotidle, Appium1.22.3 HTTP200/ready. Whole Grid8registered/8idle/0busy, all8Appium endpointsready. No diagnostic or product test session created, so session/UiAutomator2 execution is untested in this check. The exact phone-side recovery action is not independently established. No agent external changes; no new central TODO action. All verification commands finished; no background operation remains.

## Samsung A55 isolated failure — 2026-11-10 15:08 MSK

Supersedes the13:19MSK readiness-only snapshot for session health. User stopped production Appium at14:59:08MSK. Read-only ADB identified model SM-A556E/Android15, bootcomplete, available Android services and registered UnicodeIME. A user-approved localhost-only Appium canary failed its first session at15:06:33MSK: installation of UiAutomator2 androidTest APK exceeded20000ms. Server4.27.0 is installed but server.test remains absent. No Grid routing or target parallelism was involved. Temporary Appium removed, no sessions/forwards/15903listener remain; production staysstopped, A55 absent from7-slotGrid. Underlying installer failure and recovery remainunproven. [Evidence and authorization](../../log/2026-11-10-android-farm-a55-isolated-check.md).

## Samsung A55 Play Protect blocker and isolated recovery — 2026-11-10 15:19 MSK

Supersedes the15:08MSK unknown-installer snapshot above. Read-only metadata confirms bundled UiAutomator2 androidTest APK targetsAPI30 on Android15. After separately approved wake/swipe, Play Protect visibly blocked io.appium.uiautomator2.server.test due to its older Android target; identical direct install stillwaited120s. User reported disabling Play Protect; agent did not change protection. Same20sinstall-timeout localhost canary then passed3/3create/command/quit cycles (create7.449/4.749/3.904s), both helper APKs installed, each quit released15903. Temporary Appium removed, sessions/forwards0, production Appium remainsintentionallystopped. Grid-path/product tests and production return remainunverified; disabling protection is a retained user change. [Evidence and approvals](../../log/2026-11-10-android-farm-a55-isolated-check.md).

## Samsung A55 production return verified — 2026-11-10 15:22 MSK

User started Appium at15:20MSK. Read-only fresh-inventory/Hub check12:21:57UTC confirmed A55 registeredidle at192.168.30.31:15003; Appium active/running/ready, ADBdevice and Android services responding. Grid8registered/8idle/queue0. Supersedes the intentionallystopped state in15:19MSK section above. Earlier3/3isolated sessions passed after user disabled Play Protect; no new Grid-path session or product job was launched. [Evidence](../../log/2026-11-10-android-farm-a55-isolated-check.md#user-started-production-return--2026-11-10-1522-msk).

## Resource monitoring decision — 2026-11-12

The user explicitly cancelled the separate manual memory/iowait/free-disk follow-up for M-K0057/M-K0058 because existing Zabbix monitoring already covers these resources. The corresponding central TODO entry is closed as cancelled, not implemented. Do not recreate this standalone follow-up merely from the historical resource peaks. Historical measurements and causal uncertainty remain evidence; this decision does not prohibit using Zabbix data during a specifically requested incident diagnosis. No monitoring configuration, alert, host or service was changed.

## Backlog audit — 2026-11-12

Latest backlog audit confirms no separate Grid4444checks in Zabbix (84OSitems,0active-checkitems); retain application-level Grid monitoring as a gap. Earlier active-check timeout is historical, not a confirmed current issue. Preparation still masks adb.sh/emulator errors in CI; adb_pkg.sh is no longer invoked. Watchdog/overlay/Appium-version work remains an optional proposal, not a current blocker. [Evidence and scoped results](../../log/2026-11-12-android-farm-backlog-relevance-audit.md).

## Gate_K cleanup ownership — 2026-11-12

The user assigned legacy Gate_K cleanup to another employee. Its central backlog entry is closed as transferred; do not recreate it as agent-owned work without a new request. No claim that cleanup was performed. The earlier DNS incident remains resolved.

## Partial device failure policy — 2026-11-12

The user rejected stopping the entire Android autotest job when preparation fails on one device: other devices can still execute tests. This supersedes the earlier blanket fail-fast/job-stop proposal. Preserve operation on remaining devices; report individual preparation errors and match emulator service lists to actual per-host inventory. Do not blindly remove all tolerance or convert one-device failure into whole-job failure. This discussion authorizes knowledge/backlog correction only, not implementation, device quarantine, service restarts or other external changes. No policy for total farm unavailability was decided. The user subsequently clarified that the same rule applies inside adb.sh: failure on one device must not stop preparation of other devices. Absence of a global stop or set -e is not itself a defect. Do not introduce script-wide abort-on-error or call this tolerance a bug; any reporting changes must preserve processing of remaining devices.

## Emulator preparation preserves stopped services — 2026-11-12

The user explicitly rejected restarting stopped emulator services. For the current Android CI preparation proposal, skip absent and stopped services; restart only running emulator services. Do not use restart on every existing unit, since restart starts an inactive unit. Preserve partial-device failure tolerance and leave adb.sh unchanged. This is a scoped planning constraint; no implementation, service action or repository permission is granted by this clarification.

## Preparation proposal cancelled — 2026-11-12

The user declined emulator-preparation changes because the farm currently works and this change is not worth doing. The central preparation entry is closed as cancelled, not implemented. Earlier partial-device and stopped-state discussion remains historical design context, not pending work. No CI, adb.sh or service changes performed. Do not recreate the preparation proposal from historical missing-emulator messages without a new request or concrete newly reported problem. [Decision evidence](../../log/2026-11-12-android-farm-backlog-relevance-audit.md#emulator-preparation-proposal-cancelled--2026-11-12).
