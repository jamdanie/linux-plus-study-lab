# Open one hint at a time

<details><summary>Why can I see current but never open it?</summary>

Run `readlink "$lab/current"`. Compare the printed name with `ls "$lab/reports"`. A directory entry for a symbolic link can survive the removal of its destination.

</details>

<details><summary>Where does the relative path start?</summary>

Start at the directory containing current. From there you enter reports once. A target beginning with the temporary directory’s absolute path will fail the portability check.

</details>

<details><summary>What permission is missing?</summary>

The original approved file has mode 600. Owner read and write contribute 6. Group read contributes 4 in the middle position. Others get 0. Apply the change to the approved file.

</details>

[Return to the ticket](README.md)
