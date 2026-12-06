---
system: jenkins
status: verified
checked: 2026-12-04
tags: [selenium, traefik, webdriver]
---
# Selenium Grid command EOF in web test build 3557

## Task

Investigate repeated browser communication errors in [Jenkins build 3557](https://build.youdo.sg/job/youdo_web_testing_one/3557/console) and trace one affected method on the test stand.

## Findings from the build

All 32 reported EOFs mapped by session and timestamp to two consecutive requests for the same WebDriver command in Traefik. Each request ended with 499 after 50.005–50.008 seconds. The command was navigation in 22 sessions and click in 10. A Chrome node logged an interrupted request at the time of each reported EOF. The sessions spanned 13 pods. In 22 sessions the subsequent stop was requested by QUIT. The other ten reached inactivity handling later.

The VK TCP/80 listener for the Traefik service had client and member data timeouts of 50000 ms when inspected after the build. This matches the failure threshold. No listener log identifying the first TCP close was available. For the first click the edit document returned 200 in 0.100 seconds, and the same session later returned its edit URL. The original build archived no browser network trace.

## Local diagnostic

Local Maven 3.9.9 runner with a temporary source export of 174d16e and Chrome in the same Grid. Selected only BonusPaymentTestSuite.testChangePaymentInTaskWithBonusPaymentWithoutOffer. Disabled framework retries and omitted the suite-wide stand configuration hooks in the temporary export. The first approved attempt created the fixture but failed at cookie setup because recording suppressed the normal initial navigation. The second approved attempt restored openHost immediately after attaching the Network and Page recorder.

The second attempt reproduced the click failure. The edit navigation returned its HTML in 169 ms and reached DOMContentLoaded in 962 ms. The async script at privacy-cs.mail.ru/static/sync-loader.js failed with net::ERR_CONNECTION_TIMED_OUT after 193.48 s. The main document load fired at 193.85 s, immediately after this failure. During the wait the Chrome pod resolved the hostname to 95.163.52.89 and its TCP socket to port 443 was in SYN_SENT with four retransmissions. Traefik recorded both click attempts as 499 after 50.008 and 50.007 seconds. This identifies the blocking dependency for the reproduced test. Attribution to every other failing method in 3557 or to a specific network filtering point remains unverified. No Jenkins, Grid or repository settings changed. The minimal trace evidence for incident follow-up is in ~/ai-data/jenkins-3557/edit-navigation.json.

## Dependency owner

The youdo monolith renders Counters/Pixels from CommonLayout.cshtml when isModeration is false. Pixels.cshtml registers a Rating@Mail.ru pageView and inserts top-fwz1.mail.ru/js/code.js. The vendor code fetches privacy-cs.mail.ru/static/sync-loader.js when it lacks a fresh cached fpid. The local browser trace captured code.js 0.09 seconds before sync-loader.js on edit navigation. The UI test belongs to youdo.static.
