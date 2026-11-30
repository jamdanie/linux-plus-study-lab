# Restore the port change and the unchanged rack label

Use Bash and GNU tar on Ubuntu. Run both blocks in one terminal. Everything stays in a new temporary directory. GNU tar uses a snapshot file during backup to remember what it previously saw.

```bash
work=$(mktemp -d)
cd "$work" || exit
mkdir source recovered
printf 'R07\n' > source/rack
printf 'port 7\n' > source/uplink
tar --listed-incremental=state.snar -cf full.tar -C source .
sleep 1
printf 'port 12\n' > source/uplink
tar --listed-incremental=state.snar -cf change.tar -C source .
tar -tf change.tar
```

Look for uplink in the change set. Predict which version of the port you will read after each extraction. Use the empty recovered directory as the destination throughout.

```bash
tar --listed-incremental=/dev/null -xf full.tar -C recovered
cat recovered/uplink
tar --listed-incremental=/dev/null -xf change.tar -C recovered
cat recovered/rack recovered/uplink
diff -r source recovered
echo "$?"
```

Expect port 7 after the baseline, then R07 and port 12 after the change. A final diff status of 0 means the restored tree matched the source in this exercise. Incremental extraction can remove destination entries to reproduce the archived state, which is why this lab uses a fresh destination.

[GNU tar manual](https://www.gnu.org/software/tar/manual/html_node/Incremental-Dumps.html)
