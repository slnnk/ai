---
system: ios-ci
status: verified
checked: 2026-12-14
tags: [ruby, runner, architecture]
---
# iOS job 3283802: Ruby Prism native architecture mismatch

## Task
Tracked under [DevOps-911](https://youtrack.youdo.com/youtrack/issue/DevOps-911), as specified by the user on 2026-11-09 for these runner/job repairs.

Explain the failure of [Unit tests job 3283802](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/jobs/3283802). Diagnosis only; no remediation requested.

## Context
Runner `idcn-10` (ID 93), pipeline 142560, MR 3283, commit `7f13df1a01915d4002c504f9ffd26c1b608c653e`. Job failed on 2026-11-09 at 16:19 MSK after 28 seconds. Local checkout `/home/slnnk/git/YouDoApp` was inspected read-only; its cached HEAD `abc9cbaa411516f335ec5e5e0997a5982105507f` differs and the job SHA is absent locally. No remote fetch or source-code diagnosis was necessary for the explicit runtime failure.

## Actions
Read job metadata and full trace through GitLab GET. Evidence saved under `~/ai-data/ios-ci/3283802/`. No runner commands, CI retries, repository edits or external mutations.

## Findings
`rbenv global 3.2.2` is followed by `gem install bundler`. RubyGems documentation generation loads RDoc 8.1.0, RBS 4.1.3 and Prism 2.1.0. Loading `prism.bundle` fails with `mach-o file, but is an incompatible architecture (have 'arm64', need 'x86_64')`. The Ruby process expects x86_64, while this native extension is arm64; how this mixed installation arose is unverified. The runner executable reports arm64; this does not establish the architecture of all subprocesses. `Successfully installed bundler-4.0.24` appears, but the command exits 1 due to the documentation hook. Build/test execution is not reached; the missing JUnit artifact is secondary.

## Changes
Diagnostic note and local evidence only.

## Status and risks
Runner repair completed on 2026-11-09 after explicit user approval. Prism 2.1.0 is now x86_64 and loads in the existing x86_64 Ruby 3.2.2. The original `gem install bundler` command passes, including documentation generation. The user subsequently reported that the job now works. This is user-reported recovery; the final CI status and full test results have not been independently verified. The agent performed no job retry. Earlier diagnosis-only status below is historical and superseded by the repair section. No background work remains. No additional implementation has been commissioned or added to the central backlog.

## Follow-up: Xcode update and read-only runner checks
The user reported a developer updated Xcode and asked for cause and repair guidance. Read-only SSH to `iosdev@192.168.30.144` confirmed:

- Host architecture `arm64`; Ruby binary is Mach-O x86_64, reporting Ruby 3.2.2 / `x86_64-darwin24`.
- Prism native bundle is Mach-O arm64. Ruby mtime: 2025-10-02 13:54:23; Prism mtime: 2026-11-09 16:07:52; Xcode.app mtime: 2026-11-09 14:40:58 (runner-local timestamps, not an installation audit trail).
- Selected Xcode 27.2 build 27B52, developer directory `/Applications/Xcode.app/Contents/Developer`.
- Prism Makefile has `CC = clang`, empty `ARCH_FLAG`, and `arch = x86_64-darwin24`. Its compiler commands omit `-arch`.
- Current `/usr/bin/clang -dumpmachine` returns `arm64-apple-darwin27.2.0`; explicit `-arch x86_64 -dumpmachine` returns `x86_64-apple-darwin27.2.0`.

The confirmed mechanism is an Intel Ruby loading an ARM extension built without an explicit architecture. The Xcode update plausibly exposed the existing configuration weakness when Prism was rebuilt; historical compiler selection and the installer command are unverified. An Xcode update alone is not evidence that existing native binaries were converted.

Proposed minimal repair, not executed: under the runner account and Ruby 3.2.2, run `ARCHFLAGS="-arch x86_64" gem pristine prism --version 2.1.0`, then check loading with `ruby -rprism -e 'puts Prism::VERSION'` and repeat the original Bundler command. RubyGems documents native extension rebuilding in [gem pristine](https://guides.rubygems.org/command-reference/). Success remains unverified; further incompatibilities may appear. CI prevention can explicitly set the native extension architecture while this Ruby remains x86_64. A full move to ARM Ruby requires a separate reviewed migration with fresh native gems. `gem install bundler --no-document` only bypasses the failing documentation path.

No repair, repository change, CI retry or other external mutation was performed. Guidance task complete; no newly commissioned implementation or backlog action. All SSH calls completed; no background work remains.

## Approved repair and verification
The user approved the proposed repair with `Сделай` and additionally reported a macOS update. `sw_vers` confirms macOS 27.2 build 26B123. This complements the observed mismatch between the old Ruby `x86_64-darwin24` and current toolchain `darwin27.2.0`; the precise update/installation history remains unverified.

A backup of the original native bundle was saved on the runner at `/tmp/prism-2.1.0-before-3283802-20261109163925.bundle`. The first attempt with `ARCHFLAGS="-arch x86_64" gem pristine prism --version 2.1.0` completed rebuilding but still produced arm64; the Ruby load check failed and prevented the following Bundler command. Do not treat ARCHFLAGS alone as a working fix for this Ruby installation.

The successful scoped repair used the existing rbenv Ruby 3.2.2 bin directory first in PATH, without changing the global Ruby selection:

```bash
export PATH="/Users/iosdev/.rbenv/versions/3.2.2/bin:$PATH"
export RBENV_VERSION=3.2.2
gem install prism --version 2.1.0 --platform ruby --no-document -- --with-cflags='-arch x86_64' --with-ldflags='-arch x86_64'
file /Users/iosdev/.rbenv/versions/3.2.2/lib/ruby/gems/3.2.0/gems/prism-2.1.0/lib/prism/prism.bundle
ruby -rprism -e 'puts "Prism loaded: #{Prism::VERSION}"'
gem install bundler
ruby -rrdoc -rrbs -rprism -e 'puts "Documentation dependencies loaded successfully"'
bundle --version
```

Results: native bundle `Mach-O 64-bit bundle x86_64`; Prism loaded `2.1.0`; Bundler `4.0.24` installed and documentation generated without error; RDoc/RBS/Prism load check passed; shell exit 0. There was no ARCHFLAGS environment variable in the final verification command, so the original Bundler installation succeeds without a persistent architecture override. Explicit build arguments are stored by RubyGems for this gem; other future native gem installations are outside the verified scope. No repository changes, persistent global environment overrides, CI retries or service restarts. All task SSH sessions finished.

## User confirmation
On 2026-11-09 the user reported `job теперь работает` after the runner repair. Record this as user-reported job recovery, without inferring a final successful pipeline or completed test suite. No further action was requested; no additional remote checks or mutations were performed. The repair is complete and no task backlog action remains.

## Portable lesson
none

## Recurrence on December 10

[Build beta ad-hoc job 3364511](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/jobs/3364511) on runner `idcn-10` failed at `gem install bundler` under Ruby 3.2.2. The RDoc/RBS load chain reached Prism 2.2.0 and failed with `have 'arm64', need 'x86_64'`. RubyGems reported Bundler 4.1.2 installed, but the command returned exit status 1 before Fastlane. The November repair was for Prism 2.1.0. December evidence comes from GitLab metadata and trace. The installation history of Prism 2.2.0 remains unverified. The initial request was diagnostic.

### Approved December repair

The user requested a fix and then approved the described runner change with `Да`. Read-only SSH confirmed the local Ruby 3.2.2 executable was x86_64 and the installed Prism 2.2.0 bundle was arm64. Backed up the original bundle to `/tmp/prism-3364511.8Ov8Xk8w/prism.bundle` on the runner. Reinstalled Prism 2.2.0 with the explicit compiler and linker flags from the November repair, substituting only the gem version.

Verified the repaired bundle is x86_64 and Ruby loads Prism 2.2.0. The original `gem install bundler` completed with documentation and exit 0. Combined RDoc, RBS and Prism imports passed and `bundle --version` reported 4.1.2. The SSH session finished. GitLab job 3364511 was not retried. The scope was the runner repair and RubyGems verification. Future Prism versions have not been tested.

### December update history and installing job

Read-only checks on `idcn-10` confirmed macOS 27.2 (26B123), selected Xcode 27.2 (27B52) and CLT 27.2. `softwareupdate --history` and `system_profiler SPInstallHistoryDataType` place the latest recorded macOS, Rosetta, Xcode and CLT installations on November 9. Subsequent Apple entries through November 21 are security data updates. There was no later toolchain update in the recorded history. Current default `clang -dumpmachine` reports `arm64-apple-darwin27.2.0`.

The cache file `prism-2.2.0.gem` dates to December 10 at 03:51:54 MSK. The backed-up ARM bundle has an mtime of 03:52:07 MSK, while the repaired 2.1.0 bundle still has its November 9 timestamp. GitLab runner 93 reports one overlapping job, [Unit tests 3364483](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/jobs/3364483#L66), started 03:51:23 MSK. Its trace shows `gem install bundler` passed before `bundle install` fetched Prism 2.2.0 and installed it with native extensions. The trace and filesystem timestamps identify that job as the source of the new gem. The later ad-hoc job failed when RubyGems documentation loaded it in x86_64 Ruby. The December trace does not show the actual compiler invocation.

### Why Bundler selected Prism 2.2.0

The GitLab job used commit `bbbad57ee0da5c2ff942e3bd8cb39ad22ac36b34`. At that revision `Gemfile.lock` is absent from Git and explicitly ignored. The restored CI cache contains Xcode SourcePackages paths. The unit test trace shows a new dependency resolution against RubyGems, and its resulting [Gemfile.lock artifact](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/jobs/3364483/artifacts/file/Gemfile.lock) records Prism 2.2.0. Fastlane 2.240.0 brings IRB 1.19.0, which requires Prism >= 1.3.0 and brings RDoc 8.1.0, which requires Prism >= 1.6.0. ActiveSupport 7.0.8 also brings Minitest 6.1.0, which allows Prism >= 1.5 and < 3. RubyGems [version metadata](https://rubygems.org/api/v2/rubygems/prism/versions/2.2.0.json) dates release 2.2.0 to December 8 at 18:10 UTC. Unit tests publishes the generated lock as a pipeline artifact. It is not a lockfile input to that dependency resolution.

## Task metrics: ios-ci-3364511-runner-repair

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "ios-ci-3364511-runner-repair",
  "created": "2026-12-10T10:52:36.585545+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "ops",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Explicit runner repair approval. Prism 2.2.0 x86_64 loaded, original gem install bundler completed and RDoc/RBS imports passed.",
  "updated": "2026-12-10T10:52:36.585637+03:00"
}
```

## December 14 native gem repair

[Pipeline 145000](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/pipelines/145000) ran on `idcn-10`. The [first bump job](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/jobs/3356285#L34) installed Prism 2.3.0, strscan 3.2.0 and bigdecimal 4.1.4 via `bundle install`. Fastlane failed loading [strscan](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/jobs/3356285#L181). The [retry](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/jobs/3378362#L18) failed earlier in the RubyGems documentation hook loading Prism. The job revision `cd5c336d1fe0082fb8adadf0e936675a0d08e9f3` was available in the existing YouDoApp checkout without fetching. Git ignores the lockfile. A successful bump would push to `develop`.

The runner's Ruby 3.2.2 reports `x86_64-darwin24`. Its `ARCH_FLAG` is empty, as are the Prism and strscan Makefile flags. Clang defaults to arm64. Exact-version loads reproduced the mismatch for the three new gems plus erb 6.1.0 and io-console 0.9.6, whose cache files date to December 11. Unpinned Ruby imports can select older working copies.

The user approved backup, local rebuild and verification of these five versions only. No running runner jobs at preflight. Backup of ten original bundles under `/tmp/ios-3378362-20261214-55327-ubla9y` on the runner (2.4 MiB). Built the cached gems in temporary storage with `--with-cflags='-arch x86_64' --with-ldflags='-arch x86_64'`. The first test directly required the Prism binary and missed the Ruby definition of `Prism::CurrentVersionError`. No live changes occurred at that point. Rechecked originals against backups and used the public Ruby entry point on the next build. Verified staged architecture and loading, then replaced only the matching bundles in `gems` and `extensions`.

All ten installed copies matched the x86_64 builds. Exact imports passed. `RDoc::RubygemsHook.load_rdoc` loaded RDoc 8.1.0, RBS 4.1.3 and Prism 2.3.0. Prism parsed a sample. Temporary copies of Gemfile and Pluginfile matched the job SHA by content. `bundle lock --local` selected all five versions, `bundle check` passed and `bundle exec fastlane --version` returned 2.240.0. Fastlane warned of future Ruby 3.3+ requirements. No persistent build settings, application edits, CI retry, remote Git change or release action. New versions can still fail. See the [prevention proposal](../../../../TODO.md#ios-ci).

### Scoped prevention check

The user asked how to prevent the next recurrence. A read-only probe on December 14 under the runner's Ruby 3.2.2 showed an empty `$ARCH_FLAG` in `ruby -rmkmf` by default. With the process-local setting below, it printed `-arch x86_64`. The installed `mkmf.rb` parses `CONFIGURE_ARGS` with Shellwords, so the inner quotes keep the target together. The existing Prism and strscan Makefiles consume `$(ARCH_FLAG)` in both `CFLAGS` and `DLDFLAGS`.

```bash
export CONFIGURE_ARGS="${CONFIGURE_ARGS:+$CONFIGURE_ARGS }--with-arch-flag='-arch x86_64'"
```

Candidate for the existing [proposal](../../../../TODO.md#ios-ci): in the project's `.rbenv` setup, scope this to dependency installation in a subshell on Intel Ruby for Darwin. No persistent change or build was requested. The parser check does not prove a clean Bundler build or cover extensions with custom build systems. The earlier five repairs used explicit compiler and linker flags.

### Isolated Bundler comparison on December 14

The user approved testing the proposed option. With Ruby 3.2.2 and Bundler 4.1.2 on `idcn-10`, two empty temporary projects each ran `bundle install --local` from the same cached Prism 2.3.0 package (SHA-256 `1a12f07cfc8627ae13036759d3b02347752badaadd596a2e98b88d12f38d3ad3`). Each had a separate home and install path with shared gems disabled. Both compiled native extensions and Bundler exited successfully.

- Control with no override: empty Makefile `ARCH_FLAG`, arm64 per `lipo -archs`, isolated load failed with `have 'arm64', need 'x86_64'`.
- Intel Ruby guard and `CONFIGURE_ARGS="--with-arch-flag='-arch x86_64'"` at install time: Makefile `ARCH_FLAG = -arch x86_64`, x86_64 per `lipo`. Without the override at runtime, `bundle exec ruby` verified the exact loaded file identity, version and successful `Prism.parse`.

Temporary directories were removed. The cached package, working Prism binary and user Bundler configuration matched the starting state. This experiment proves the option for Prism only. No permanent change or job launch by the agent.

The separately started [job 3378372](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/jobs/3378372) completed successfully at 16:57 MSK after the earlier repair, without the experimental setting. Its trace and the job revision show that [Fastlane](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/blob/cd5c336d1fe0082fb8adadf0e936675a0d08e9f3/fastlane/Fastfile#L964) calls [generate.sh](https://gitlab.youdo.sg/team-youdo-ios/YouDoApp/-/blob/cd5c336d1fe0082fb8adadf0e936675a0d08e9f3/generate.sh#L11), which removes the lockfile and runs `bundle exec bundle install`. The earlier subshell proposal would miss this second install. The [updated proposal](../../../../TODO.md#ios-ci) scopes the export to the job after selecting Intel Ruby, preserving existing options. The full pipeline with that change remains untested.

The follow-up on `generate.sh` checked the fetched `develop` revision `c8052dba1075c52ae2688af2bc72ba59ac0cff01`. The CI file, Fastfile, generator and `Utils/common.sh` match the failed job revision. Neither shell script clears `CONFIGURE_ARGS`. On the runner, a read-only Ruby process with Bundler loaded spawned Bash via `system` and the child Ruby reported `$ARCH_FLAG` as `-arch x86_64`. Keep the second installation because the generator cleans ignored files including the lockfile. A job-wide export needs no generator edit. The probe did not run Fastlane or the generator.

## Task metrics: ios-ci-3378362-runner-repair

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "ios-ci-3378362-runner-repair",
  "created": "2026-12-14T16:51:05.085061+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "ops",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Verified repair plus fresh isolated control and candidate builds. Only the flagged build loaded and parsed. A second install in generate.sh requires job-wide scope.",
  "updated": "2026-12-14T16:57:09.137729+03:00",
  "operations": {
    "ios-ci-rebuild-native-ruby-gems": "2026-12-14T16:51:41.943027+03:00",
    "ios-ci-test-bundler-architecture": "2026-12-14T16:57:09.137686+03:00"
  }
}
```
