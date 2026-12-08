---
system: nomad-test
status: verified
checked: 2026-12-07
tags: []
---
# DevOps-934 Elasticsearch seed disk retype

## Summary

The user requested an MR to change the two existing Elasticsearch seed disks on share-test01 to ceph-ssd and run the Terraform plan in GitLab CI. Jenkins 6003 could not create an SSD volume from the prior HDD snapshot.

## Publication

The user corrected the proposed issue from DevOps-894 to DevOps-934 and approved DevOps-934-retype-es-seed-disks from origin/master at 1378066. Only the volume_type of share-base-thin and share-base-thick changed. Both terraform fmt -check -recursive and git diff --check passed. The second approval covered the exact patch, commit, MR text and CI. The snapshot matched, the staged patch and commit were inspected and GitLab verified the [published MR](https://gitlab.youdo.sg/sysadmins/vkcloud-tf/-/merge_requests/17) against commit 4f5ee89df2af4e0b5369fcd7bd72cae598cc8562 and target master. Commit subject: switch elasticsearch seed disks to ceph-ssd. MR title: DevOps-934 Switch Elasticsearch seed disks to ceph-ssd. Original approved body and proposal are under ~/ai-data/gitlab-workflow/DevOps-934/vkcloud-tf/. No merge or apply requested.

[GitLab plan:test](https://gitlab.youdo.sg/sysadmins/vkcloud-tf/-/jobs/3350485) succeeded. Both disks will update in-place from ceph-hdd to ceph-ssd. Plan: 0 to add, 2 to change, 0 to destroy. Both validation jobs passed.

[Master apply:test 3350749](https://gitlab.youdo.sg/sysadmins/vkcloud-tf/-/jobs/3350749) succeeded at 11:51 MSK. Terraform changed two volumes, with zero creates and destroys. Independent Cinder GETs found both original seed UUIDs in-use, each with one attachment and type ceph-ssd. The plugin cache directory warning did not prevent apply.

[AWX job 351](http://awx.dev.youdo.corp/#/jobs/playbook/351/output) finished successfully at 11:53:50 MSK. Cinder reported new thin (5 GiB) and thick (40 GiB) snapshots available, created at 08:53:35 and 08:53:43 UTC from the expected retyped seed UUIDs.

Jenkins dynamic_deploy 6005 on test6 passed the Elasticsearch restore and advanced to application deployment. Cinder reported test6-vk-csi-es in-use, 40 GiB ceph-ssd, from the thick snapshot created by AWX 351. The user ended monitoring after the Elasticsearch stage.

The user revised the YouTrack draft to first-person singular and omitted the restore check, then approved posting. Published the revised [DevOps-934 comment](https://youtrack.youdo.com/issue/DevOps-934#focus=Comments-74-125918.0-0) with both MR links and AWX 351 and verified its exact text by GET.
