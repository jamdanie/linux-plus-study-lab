# Did the restore meet both targets?

Use this fictional incident log. All times are local on the same day. Inventory changes continuously.

| Time | Event |
| --- | --- |
| 13:40 | Last usable inventory captured |
| 14:05 | Overwrite takes the service out of use |
| 14:14 | Extraction completes |
| 14:23 | User confirms a valid inventory and service resumes |

The RPO is 15 minutes and the RTO is 20 minutes. Calculate the age of the recovered data at the incident and the length of the outage before looking below.

<details><summary>Check your calculations</summary>

14:05 minus 13:40 is 25 minutes. The recovery point misses the 15-minute target by 10 minutes. 14:23 minus 14:05 is 18 minutes. Service resumes within the 20-minute target, with two minutes to spare. Stopping the outage clock when extraction finishes would omit the verification work.

</details>

For a second round, move only the capture to 13:55. The lost interval falls to 10 minutes while the outage remains 18 minutes.
