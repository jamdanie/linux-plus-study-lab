# Watch a copy and a link diverge

Run this in Bash on a [free Ubuntu playground](https://killercoda.com/playgrounds/scenario/ubuntu). Predict which path will show port 17.

```bash
(
  cd "$(mktemp -d)" || exit 1
  printf 'port 7\n' > approved
  cp approved snapshot
  ln -s approved current
  printf 'port 17\n' > approved
  cat snapshot current
  mv approved archived
  readlink current
  if [[ -L current && ! -e current ]]; then
    echo "Dangling link"
  fi
)
```

The snapshot keeps port 7. The link follows the update to port 17. After the rename, readlink still prints approved because the stored path stayed the same. The last test confirms the link exists while the referenced file is missing.

Replay with the rename line omitted. Explain why the final message disappears.
