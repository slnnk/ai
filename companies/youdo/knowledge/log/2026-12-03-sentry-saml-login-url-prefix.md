---
system: sentry
status: verified
checked: 2026-12-03
tags: []
---
# Sentry SAML login returns HTTP 500

## Findings

GET /auth/login/sentry/ returned the sign-in form. Three POST requests returned HTTP 500 at 23:48–23:50 MSK. Sentry web 26.8.0 logged `sp_acs_url_invalid,sp_sls_url_invalid`. Its SAML provider builds both URLs from system.url-prefix. The application option resolved to an empty string in the production web pod although the database held https://sentry.youdo.com. The mounted config defined only system.internal-url-prefix and the external prefix environment variable was absent.

## Status

Diagnosed read-only. Proposed supplying the external URL through the managed configuration, then verifying the generated SAML metadata and the sign-in flow. No rollout performed.
