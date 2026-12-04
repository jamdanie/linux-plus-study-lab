# Share a cable note with the next shift

Trace one cable in the optional paid [Data Center Simulator](https://store.steampowered.com/app/4535710/) or use the [free rack exercise](rack-ticket.md). Record only the endpoint labels you can see. Suppose the technician who writes the note should be able to edit it and the owning group should be able to read it.

Open a [free Ubuntu terminal](https://killercoda.com/playgrounds/scenario/ubuntu). Run the block and type your observed endpoint labels when prompted.

```bash
(
  cd "$(mktemp -d)" || exit 1
  umask 027
  read -r -p 'Cable endpoints: ' endpoints
  printf '%s\n' "$endpoints" > cable-note
  stat -c '%a %A %U %G %n' cable-note
  cat cable-note
)
```

For a portfolio entry, put your drawing or simulation screenshot next to the terminal reading. Identify the owner, owning group and mode actually shown. The private temporary parent directory keeps this exercise isolated. A real shared handoff would also need the intended group ownership, permitted directory traversal and a read test as the receiving account.
