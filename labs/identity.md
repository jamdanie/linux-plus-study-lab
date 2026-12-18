# Find the owner and group

Linux+ XK0-006 objective 2.2 · [Table of contents](../README.md)

Before changing access on a ticket, whose account and file are you actually looking at?

Linux tracks users and groups with numeric IDs. id shows the identity of the running account, while stat identifies the owner and group attached to a file.

## Try it in Bash

Start in a fresh temporary directory in an Ubuntu terminal. Run the lines in order.

```bash
cd "$(mktemp -d)"
touch shift-note
id -un
id -Gn
stat -c 'owner=%U group=%G mode=%a' shift-note
```

## Read the result

Compare the reported owner with your username. Group membership helps explain which permission bits can apply to someone other than the owner.

**Check yourself.** Does seeing a group name on a file mean every member can edit it?

<details><summary>Show answer</summary>

Check the mode. A group can own a file with no group write permission.

</details>

## Which three bits are mine?

Try this as a regular user on the shift-note you just made. Predict whether belonging to its group gives you a second chance.

```bash
printf 'rack 6\n' > shift-note
chmod 040 shift-note
stat -c '%U %G %A' shift-note
cat shift-note
chmod 600 shift-note
cat shift-note
```

With ordinary mode bits, the owner match settles which class applies. At 040, group members have read access but the owner’s bits are empty. Your first read fails even if you belong to that group. At 600, the owner can read and write. Use only the temporary practice file.

[Next, follow a name through a directory](../games/locked-note/README.md).
