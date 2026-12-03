---
system: zabbix
status: verified
checked: 2026-12-03
tags: []
---
# Production GitLab certificate monitoring on youdo.sg

## Task

The user approved a new production host youdo.sg for the gitlab.youdo.sg certificate and specified the Sites and All groups.

## Findings

Host 10598 belongs to exactly those groups. Enabled daily external item 4127645 targets gitlab.youdo.sg on port 443 with matching SNI. Enabled trigger IDs 600659 through 600663 implement thresholds below 0, 7, 15, 30 and 60 days, with priorities and dependencies copied from youdo.com. API read-back verified the configuration. Direct execution as the zabbix user returned 86 days. The first scheduled item value was pending immediately after creation.

## Additional certificate on the same host

After user confirmation, added daily external item 4127646 for public-test.youdo.sg:443 with matching SNI. Verified item settings and all five enabled triggers (600664–600668) against the GitLab check, including severity and dependencies within the new set. The direct script check returned 82 days. The scheduled item had no sample at verification time.

Following confirmation, added daily external item 4127653 for build.youdo.sg:443 with matching SNI and triggers 600674–600678. Their problem names include balancer-test01. Updated the five existing public-test.youdo.sg trigger names (600664–600668) to include balancer-test02. API read-back verified all ten names, expressions, priorities and dependency chains. The explicit event name is empty, so new problems use the trigger name. Direct build.youdo.sg script result before creation was 82 days.

## DevOps-930 verification

The user identified DevOps-930 as the parent issue. On the subsequent API check both GitLab and public-test items were unsupported: their script output contained a sed Broken pipe diagnostic alongside 86 or 82, which the numeric item rejected. The build item had no recorded sample. The separate youdo.com item still showed its earlier bc error. These observations supersede the initial pending-sample status above.

Next API read-back confirmed build.youdo.sg also became unsupported with the sed Broken pipe diagnostic followed by 82. All three items had lastclock zero.

## DevOps-930 recovery verified

After approval, replaced both PEM range filters in /data/zbx_env/externalscripts/zext_ssl_cert.sh on sc-zabbix-01 with the tested first-certificate filter. On December 3 at 18:21:10 Moscow time, four Execute now requests produced fresh supported numeric values: youdo.com 32 days, gitlab.youdo.sg 86, public-test.youdo.sg 82 and build.youdo.sg 82. All 20 expiry triggers have known evaluation state. Only trigger 28566 (youdo.com below 60 days) is in PROBLEM. This supersedes the earlier unsupported-item findings.

## Threshold adjustment for DevOps-930

After explicit approval, removed the 30-day and 60-day triggers for gitlab.youdo.sg, public-test.youdo.sg and build.youdo.sg on host 10598. IDs removed: 600662, 600663, 600667, 600668, 600677, 600678. API read-back confirmed nine enabled expiry triggers, three per domain (below 15, 7 and 0 days), with their original expressions, names, severity and dependencies.

## DevOps-930 published comment

Approved final draft posted verbatim and verified via API, comment 74-125874. The earlier draft described the unsupported items before recovery and threshold adjustment.

```markdown
В продовом Zabbix на хосте `youdo.sg` настроены ежедневные проверки TLS-сертификатов `gitlab.youdo.sg`, `build.youdo.sg` и `public-test.youdo.sg`. Для каждого сертификата включены три триггера: осталось меньше 15 дней, меньше 7 дней и «сертификат истёк». Пороги 30 и 60 дней убраны. В тексте проблем для `build.youdo.sg` указан `balancer-test01`, для `public-test.youdo.sg` — `balancer-test02`. [Триггеры хоста youdo.sg](http://zabbix-selectel.youdo.local/triggers.php?filter_set=1&filter_hostids%5B%5D=10598&context=host)

В образ Zabbix Server добавлен `bc`, в скрипте `zext_ssl_cert.sh` исправлена обработка цепочки сертификатов. После исправления Zabbix сохранил результаты внепланового опроса 3 декабря: для `gitlab.youdo.sg` — **86 дней** до истечения, для `build.youdo.sg` и `public-test.youdo.sg` — **по 82 дня**. При том же опросе восстановилась проверка `youdo.com`: Zabbix получил **32 дня**, сработал порог «меньше 60 дней».
```
