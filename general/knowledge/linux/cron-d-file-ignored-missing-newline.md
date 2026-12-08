---
system: linux
status: verified
checked: 2026-12-07
tags: [cron, cron.d, newline, ansible, template, docker-prune]
---
# Debian cron rejects a /etc/cron.d file missing its final newline

## Symptom

A scheduled job (for example the hourly `docker image prune`/`docker volume prune` on a CI runner)
never runs, disk usage grows, but the cron file is present, readable and looks correct. Nothing in
the job's own logs, because it never starts. `journalctl -u cron` / syslog contains:

```
cron[...]: (*system*dockerclean) ERROR (Missing newline before EOF, this crontab file will be ignored)
```

## Cause

Vixie/ISC cron requires every crontab, including files in `/etc/cron.d/`, to end with a newline
character. A file whose last line has no `\n` is rejected as a whole; cron logs one error at load
time and then stays quiet. Files generated from templates are the usual culprit: the template
engine (Jinja2 in Ansible, by default `trim_blocks`/strip of the final newline in some setups) or an
editor that strips the trailing newline produces a valid-looking file that cron discards.

## Fix

1. Confirm: `tail -c1 /etc/cron.d/<file> | xxd` must show `0a`. Or `grep -c '' file` vs `wc -l`.
2. Add the newline and reload cron:

   ```bash
   printf '\n' >> /etc/cron.d/dockerclean
   systemctl restart cron
   grep -i 'cron.d\|crontab' /var/log/syslog | tail
   ```

3. Fix the generator so it cannot regress: ensure the rendered file ends in LF and check its final byte after rendering. Alternatively manage the entry with the `cron` module, which writes a
   correct file.
4. Run the missed commands once by hand and check the effect (`docker system df`).

The December 7 source check confirmed the final-newline requirement in Debian’s [crontab(5)](https://manpages.debian.org/bookworm/cron/crontab.5.en.html). The whole-file rejection above was observed in the original Debian cron log.

## Limits

- `docker container/image/volume prune` does not touch BuildKit build cache; add
  `docker builder prune --force --filter until=...` if build cache is the growing part.
- systemd timers do not have this requirement; the trap is specific to cron.
- Verified with Debian/Ubuntu `cron` 3.0pl1; other cron implementations (cronie) show a similar
  "premature EOF" message.
