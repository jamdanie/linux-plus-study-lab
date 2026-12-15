# Where did the last line go after cleanup?

Use Bash on Linux with /proc. This experiment removes only a temporary file it creates. Predict whether the shell can still read the record through its open descriptor after the filename disappears.

```bash
(
    work=$(mktemp -d) && cd "$work" || exit 1
    printf 'retained sample\n' > sample.log
    exec 3<sample.log
    rm -- sample.log
    ls -A
    readlink /proc/"$BASHPID"/fd/3
    cat <&3
    exec 3<&-
)
```

Inside the parentheses, BASHPID identifies the subshell that opened the file. The link target ends in (deleted). The directory listing is empty, but cat still reads retained sample. Removing the final name leaves the file available through an open descriptor. Its storage can be released after the last open reference closes. Repeat the block for a fresh sample.

[Compare filesystem and directory usage](../chapters/03-storage.md) · [Trace an open writer after a rename](../chapters/21-log-shift.md)
