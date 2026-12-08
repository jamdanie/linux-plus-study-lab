# Find the invisible byte

Run in Bash on a [free Ubuntu playground](https://killercoda.com/playgrounds/scenario/ubuntu). Predict the byte counts before pressing Enter.

```bash
(
  cd "$(mktemp -d)" || exit 1
  printf 'R07' > short
  printf 'R07\n' > long
  wc -c short long
  od -An -tx1 long
  sha256sum short long
  cp long duplicate
  cmp -s long duplicate && echo 'Copy matches'
)
```

The first file has three bytes. The second has four. Its last byte is 0a, the line feed. Compare the digests and then read the final comparison result. A different filename leaves the copy byte-for-byte identical.

Replay by adding a newline to the first printf format too. Both digests should now match.
