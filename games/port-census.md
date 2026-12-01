# Port census shift

Award one point for the decision and one for the evidence on each ticket.

1. The filtered labels are R08, R07, R08. A report gives three counts of one. Which stage is missing?
2. A row reads R07,7,up,was down yesterday. A whole-line search includes it. Should it count toward current down ports?
3. The report shows two down records for R08. Can you tell the technician that two cables have failed?

<details><summary>Score the shift</summary>

1. Sort the labels before uniq -c. R08 occurs twice with another rack between its occurrences.
2. Exclude it. The state field says up. Compare the third field exactly to down.
3. Report two ports marked down in the inventory. Check the capture time, expected use and endpoint state before assigning a physical cause.

</details>

[Reproduce the false match](../labs/port-field-check.md) · [Run the full census](../labs/port-census.md)
