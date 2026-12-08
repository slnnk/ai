---
system: automation-services
status: verified
checked: 2026-12-07
tags: []
---
# automation-services: devops 933 call masking test vhost

## Task

[DevOps-933](https://youtrack.youdo.com/youtrack/issue/DevOps-933) requests nginx proxying to youdo-call-masking on test stands.

## Changes and checks

The user selected call-masking.<stand>.youdo.sg on balancer_test01 and approved branch DevOps-933-call-masking-test-vhost from origin/master (fa4bed62). The first proposal used a youdo- prefix. The initial local edit targeted group_vars with a host condition. After user feedback the setting moved to host_vars/balancer_test01 and follows the existing Jinja platform loop and from_yaml pattern, inheriting the shared entries. The user then corrected the target back to group_vars/balancers_test. The final change inserts one entry into the existing group platform loop. The balancer_test02 host override already supplies its own list. The balancer_test01 host file matches HEAD. The role template sets the internal backend Host for routing. The pre-existing lb-certificate.yml edit is outside the task.

Local Ansible rendered 21 new vhosts for balancer_test01 and zero for balancer_test02. Existing vhost entries matched the base inventory list on both hosts. Verified each backend, certificate name coverage and local nginx -t with fixture paths, ports and TLS material. The user separately approved the scoped runtime rollout. Installed 21 verified configuration files on balancer_test01 only. Live nginx -t passed and reload succeeded. HTTP redirected to HTTPS on test2, TLS validation passed, and both proxied and direct GET /health returned 404. Follow-up: service source revision 39a05edd maps GET /_/healthcheck to Results.Ok("ok") in Web and Worker. HTTPS GET via the test2 hostname returned 200 and "ok" with valid TLS. This checks process responsiveness. No Swagger/OpenAPI setup found in this revision.

## Approval checkpoint

Ready proposal: commit `add call masking test vhosts`, MR `DevOps-933 add call masking test vhosts`, target master. Earlier host_vars snapshots are superseded and cannot be used for publication. The current review covers group_vars/balancers_test and the role template. User explicitly requested publication of the final diff. Published and verified [MR !1405](https://gitlab.youdo.sg/sysadmins/automation-services/-/merge_requests/1405), ready for review, source DevOps-933-call-masking-test-vhost to master, exact SHA 6b70604495b000cd4206bc794ba7065e8a2cbd11, title and description verified. Pipeline 144794 was running at verification. The unrelated local certificate playbook edit was preserved. Branch and MR AI review applies. Initial branch push excludes nginx Molecule. No deployment job.

## December 7 runtime copy

The user requested all 21 call-masking vhosts from balancer_test01 and confirmed installation and reload on the VK Cloud balancer_test02. Copied the live files into /etc/nginx/conf.d. SHA-256 matched the source for every file. nginx -t passed with the existing server_names_hash warnings. Reload succeeded and nginx was active. A TLS-verified GET to /_/healthcheck for call-masking.test2.youdo.sg pinned to balancer_test02 returned HTTP 200 and "ok". This runtime copy is outside the balancer_test02 Ansible host inventory.
