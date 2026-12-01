# Follow one rack label through the pipeline

Read each row from left to right. A semicolon in the table separates output lines. Cover the right column and predict it before revealing it.

| Operation | Input | Output |
| --- | --- | --- |
| Select down records and print rack | Six port records | R08; R07; R08 |
| Sort labels | R08; R07; R08 | R07; R08; R08 |
| Count neighboring matches | R07; R08; R08 | 1 R07; 2 R08 |
| Rank by numeric count | 1 R07; 2 R08 | 2 R08; 1 R07 |

Now skip the sort in row two. Counting neighboring matches produces three runs of length one. The two R08 records never meet. Try moving the two R08 rows next to each other in the [fixture](../fixtures/port-census/ports.csv). Why might testing only that input hide the bug?

[Run the working pipeline](../labs/port-census.md)
