# Recovery desk

Score one point for each decision and one for naming evidence that supports it. Open the answer after each ticket.

**Ticket 1.** A 14:10 full backup contains a blank inventory. A 13:58 full backup contains the expected entries. The overwrite happened at 14:05. Which set do you stage?

<details><summary>Resolve ticket 1</summary>

Stage 13:58. It predates the overwrite and contains the expected records. Verify a specific rack and port before returning it to use.

</details>

**Ticket 2.** You have a full baseline and Thursday’s differential. Wednesday’s differential is missing. Can Thursday still be restored?

<details><summary>Resolve ticket 2</summary>

Yes, if the two available sets are intact and belong to the same baseline. Thursday’s differential includes changes since that full backup.

</details>

**Ticket 3.** Extraction returns success. A technician asks whether the lost uplink entry is back. What evidence do you send?

<details><summary>Resolve ticket 3</summary>

Read the restored inventory and compare its rack identifier and port with the known-good record. A successful extraction reports that the tool finished. The content check answers the technician’s question.

</details>

[Run the restore yourself](../labs/rack-restore-chain.md) · [Test the recovery targets](../labs/restore-clock.md)
