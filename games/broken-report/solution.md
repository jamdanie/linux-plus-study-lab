# Repair walkthrough

Use the same terminal and lab variable from [setup](README.md). Confirm that the printed location is your newly created practice directory before replacing the broken link.

```bash
ln -sfn reports/approved.txt "$lab/current"
chmod 640 "$lab/reports/approved.txt"
readlink "$lab/current"
cat "$lab/current"
bash check.sh "$lab"
```

The first command replaces the practice link. The relative target stays valid if you move the entire directory together. The second sets the approved file’s mode. Expect reports/approved.txt, R07 uplink 17, status verified and a score of 4/4.

The private temporary directory limits access to the exercise. The checker verifies the file mode. To demonstrate access by another account on a shared system, you would also need its group membership and search access through every parent directory.
