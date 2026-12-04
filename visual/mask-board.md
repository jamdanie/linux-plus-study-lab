# Cover the bits the mask removes

Use the 027 row as a stencil. A dash in the mask row leaves that position alone. A letter clears the matching requested bit.

| Row | Owner | Group | Others |
| --- | --- | --- | --- |
| File asks for 666 | rw- | rw- | rw- |
| Directory asks for 777 | rwx | rwx | rwx |
| Mask 027 clears | --- | -w- | rwx |

Cover the group write column and all three others columns. Read the two surviving rows. Which object still has group x? Why?

<details><summary>Check both rows</summary>

The file ends at rw-r----- (640). The directory ends at rwxr-x--- (750). The directory requested group search and the mask left that bit alone. The file never requested group execute.

</details>

**Bonus round.** Try a 111 mask against a 666 request. The result is 666 because there were no execute bits to clear. Ordinary octal subtraction gives the wrong answer here. [Check that case in a terminal](../labs/mask-request.md).
