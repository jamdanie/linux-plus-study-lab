# Open one hint at a time

<details><summary>Which part of each line matters?</summary>

Compare the first 64 hexadecimal characters. The adjacent name tells you which file produced the digest. The approved file can arrive under a different name.

</details>

<details><summary>Why do two files look the same?</summary>

Run `wc -c "$lab"/inbox/*.txt` and compare byte counts. Inspect the final bytes with `od -An -tx1 "$lab/inbox/c.txt"`. A Unix newline appears as 0a.

</details>

<details><summary>Why does verification say the file is missing?</summary>

The manifest names report.txt. Run the verification from the directory containing the staged report. Relative paths are resolved from the working directory.

</details>
