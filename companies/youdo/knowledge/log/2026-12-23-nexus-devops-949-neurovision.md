---
system: nexus
status: verified
checked: 2026-12-23
tags: [android, maven]
---
# DevOps-949 Android NeuroVision KYC SDK publication

## Task

[DevOps-949](https://youtrack.youdo.com/youtrack/issue/DevOps-949). User requested steps 1, 3 and 4, explicitly skipped license review and left the comment outside this request.

## Context

The Android project uses [Nexus](../systems/nexus.md) group `maven-public`. The [vendor ZIP](https://neurovision.ru/wp-content/uploads/apk/neurovision-kyc-sdk-0.21.0.zip) contains a Maven layout in `sdk/android/maven`.

## Actions

Compared ZIP SHA-256 with the planning download, checked ZIP member CRCs and the AAR against both Gradle variants. All five authenticated hosted GETs returned 404 before upload. Five HTTPS PUT requests to `maven-releases` returned 201. Anonymous GETs through both hosted and group URLs returned 200 and matched SHA-256 for all five files.

An isolated Gradle 8.9 probe used a fresh cache and only `maven-public`. First attempts lacked Kotlin JVM compatibility and Compose BOM handling. With `java-base`, Android runtime attributes and a JVM compatibility rule, the SDK was the sole declared dependency. Gradle selected `material3-android:1.3.2` via the supplied BOM and resolved 96 files (130 components including root) successfully. This verifies dependency availability only. Application integration and device behavior remain untested.

## Findings

SHA-256 of verified inputs

```text
446f9540a7265d632d77618664b1c59115701f86d6d0e142f5a08b0583d972d7  kyc-sdk-0.21.0-javadoc.jar
5a730ef3ff774e489c8392b23068f0fa58c14c7069f300887b286ac2dea8e6cb  kyc-sdk-0.21.0-sources.jar
44f2e636656f906284e58ae8081e2150dd4eeb1bf51998553f6949c95994841c  kyc-sdk-0.21.0.aar
a383171db36b1ceae697cdf23b8631d296a025f921b1acb1fd5cdbe60d54ad5f  kyc-sdk-0.21.0.module
3af36233e34173a7846c1926d1481f9a02f1798051677d48ac0b240513d27c51  kyc-sdk-0.21.0.pom
cab8248bc7bcaaab766338d688f82c3055bf24cb2fceefec27e9433b7ee0f296  sdk.zip
```

## Changes

Published `ru.neurovision.kyc:kyc-sdk:0.21.0` unchanged. No application, CI or repository settings changes. YouTrack publication is recorded below.

## Open items

Step 5 requested and drafted on 2026-12-23. The issue had zero comments. The user subsequently approved only the first paragraph with plain text for the repository name. No open items.

## First YouTrack draft

````markdown
Опубликовал NeuroVision KYC SDK 0.21.0 в Nexus. Сверил SHA-256 всех пяти файлов с оригиналами из архива. В отдельном проекте проверил, что Gradle скачивает SDK и все транзитивные зависимости через `maven-public`.

В `android-youdo4` репозиторий уже подключён. Добавьте в блок `dependencies` нужного модуля:

```kotlin
implementation("ru.neurovision.kyc:kyc-sdk:0.21.0")
```
````

## Approved YouTrack comment

The user removed the integration instructions for this issue. POST returned 200. GET verified the exact text of [comment 74-126384](https://youtrack.youdo.com/youtrack/issue/DevOps-949#focus=Comments-74-126384.0-0) and its issue ID.

```text
Опубликовал NeuroVision KYC SDK 0.21.0 в Nexus. Сверил SHA-256 всех пяти файлов с оригиналами из архива. В отдельном проекте проверил, что Gradle скачивает SDK и все транзитивные зависимости через maven-public.
```

## Closure

On 2026-12-23 the user reported closing DevOps-949. A read-only YouTrack check confirmed `Fixed` and a populated `resolved` timestamp.
