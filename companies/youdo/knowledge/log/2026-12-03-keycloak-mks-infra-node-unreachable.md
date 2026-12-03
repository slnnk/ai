---
system: keycloak
status: verified
checked: 2026-12-03
tags: [incident, kubernetes]
---
# Keycloak login timeouts after worker heartbeat loss

## Task

Investigate reported access failure at auth-tech.youdo.com in mks-infra.

## Findings

At 17:45:41 UTC the control plane marked worker mks-infra-node-r0d48 Ready=Unknown after kubelet stopped reporting. Pod keycloak-keycloakx-1 entered termination. At 17:51 UTC the StatefulSet had one ready replica and the HTTP EndpointSlice routed only to keycloak-keycloakx-0. Its logs showed 15-second Infinispan timeouts waiting for the peer during authenticationSessions writes and offlineSessions reads, followed by uncaught server errors.

HTTPS GET of the public root followed redirects to the youdo account page (HTTP 200). Master realm discovery also returned 200. These probes did not test a completed login. The worker failure mechanism and recovery were unverified. Diagnostics used kubectl get, kubectl logs and HTTPS GET. No infrastructure changes.

## Worker recovery and Jenkins authorization check

At 17:55 UTC the worker renewed its lease. Kubernetes scheduled the replacement pod on the same worker. At 17:57 UTC the StatefulSet reported 2/2. Its container template had neither a readiness nor a startup probe. The public youdo realm authorization request for the Jenkins client returned 502. Traefik access records for auth-tech.youdo.com associated 502 responses with the new pod and 500 responses with the older pod. The new pod logged a one-member Infinispan view at 17:57:20 UTC. The older pod logged authenticationSessions timeouts. End-to-end recovery was still unconfirmed.
The new HTTP listener started at 17:57:49 UTC. Three subsequent Jenkins authorization probes returned two HTTP 500 responses after 15 seconds and one HTTP 200 login form after 20 seconds. The older member still waited for acknowledgements from the previous peer identity.

At 21:46 MSK the user reported that access was working again. The exact recovery time is unknown. This closes the reported access incident.
