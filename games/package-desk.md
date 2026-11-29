# Package desk

Give yourself a point for the decision and another for the evidence in each ticket.

1. Someone lists version 2.0 in the inventory because APT shows Candidate: 2.0. The same capture shows Installed: 1.8. What goes in the inventory?
2. A simulated installation proposes three additions. A teammate says all three are ready to use. Which observation settles whether they were installed?
3. A local script runs from /usr/local/bin. The package ownership search finds no match. What can you conclude?

<details><summary>Check the shift</summary>

1. Record 1.8. The candidate describes what APT would select under current policy. Keep that value in the upgrade plan.
2. Check installed status in the local package database for each name. The simulation predicts actions without applying the transaction.
3. The script ran, and the package database did not return an owner for that path. Check its deployment records before identifying who installed it.

</details>

[Try the ownership commands](../labs/trace-dpkg-query.md) · [Read the chapter](../chapters/09-packages.md)
