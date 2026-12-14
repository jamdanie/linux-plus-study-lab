# Protect the last complete report during decompression

Start in a new Ubuntu Bash terminal with GNU gzip and coreutils. This simulated export loses its last eight bytes. Predict whether direct output redirection will leave the old file available after the failure.

```bash
work=$(mktemp -d) && cd "$work"
printf 'previous\n' > report
printf 'incoming\n' | gzip -c > complete.gz
head -c -8 complete.gz > short.gz
gzip -dc short.gz > report
printf 'Status %s\n' "$?"
cat report
```

The reader fails but the report contains incoming. The shell opened the destination before the program could finish. Reset the old report and try a temporary file in the same folder.

```bash
printf 'previous\n' > report
for file in short.gz complete.gz; do
    if gzip -dc "$file" > draft; then
        mv draft report
    else
        rm -f draft
    fi
    cat report
done
```

Expect previous after the damaged input and incoming after the complete one. The fixed draft name is for this single-user temporary exercise. For an approach that creates a unique staging file, [repair the inventory publisher](../chapters/18-report-publish.md).
