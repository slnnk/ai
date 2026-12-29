---
system: nexus
status: verified
checked: 2026-12-27
tags: [android, maven]
---
# NeuroVision KYC SDK 0.25.0 publication

## Task

Publish the [vendor archive](https://neurovision.ru/wp-content/uploads/apk/neurovision-kyc-sdk-0.25.0.zip) using the [previous release procedure](2026-12-23-nexus-devops-949-neurovision.md).

## Context

[Nexus](../systems/nexus.md) hosts Android releases in maven-releases and serves Gradle consumers through maven-public.

## Actions

Completed the ZIP using HTTP ranges. Verified ZIP, AAR and JAR CRCs, POM and module coordinates, and both Gradle variants against the AAR. The user approved five PUTs without replacement. Authenticated GETs returned 404 for every path immediately before upload. All five PUTs returned 201.

## Findings

Anonymous GETs returned 200 and matched SHA-256 for all five files in both repositories. Gradle 8.9 resolved 97 files with the SDK supplied locally and transitive dependencies from maven-public.

```text
05c02199cbfa017c2927e7f785298f06cdf849c9a5dc4cbe814f53e2f12a51a1  kyc-sdk-0.25.0.aar
89f9e41fa7b37925ab78299c36d498088f8bf2dbf5e078ec39ffacc64829f92f  kyc-sdk-0.25.0-javadoc.jar
c8b00200d2f38c7cb81f2f188ff69bedbd38f71bf0d64d46be6759a75fd60326  kyc-sdk-0.25.0.module
c6923b2fcdcaa3f15677fe3426f9532eef3cf402a4fe9dd6870da20518b1a7ec  kyc-sdk-0.25.0.pom
74764e2815013eb91bd1ddbca278e9cd3e5ac9557c611fc54add49d21d86a8ea  kyc-sdk-0.25.0-sources.jar
daa273b0b7ade73ca4deceb0ef1ca42ba391fd862bd5fdaf0894a518c2e0e2ac  sdk.zip
```

## Changes

Published ru.neurovision.kyc:kyc-sdk:0.25.0 unchanged. No application or repository configuration changes.

## Status and risks

Gradle 8.9 with an empty cache and only maven-public resolved 97 files and 131 components including the root. The resolved AAR matched the vendor bytes. Application integration and device behavior were outside scope.

## Task metrics: nexus-neurovision-025

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "nexus-neurovision-025",
  "created": "2026-12-27T22:12:41.714951+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "unknown",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Five PUTs returned 201, ten reads matched and Gradle resolved 97 files.",
  "operations": {
    "nexus-maven-publish": "2026-12-27T22:12:41.715023+03:00"
  },
  "updated": "2026-12-27T22:12:41.715031+03:00"
}
```
