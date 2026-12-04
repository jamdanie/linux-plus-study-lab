# Same mask, different requests

Run this block on Linux in Bash with Python 3. Each name is created once in a fresh directory. The explicit requests let you test a case that arithmetic subtraction gets wrong.

```bash
(
  cd "$(mktemp -d)" || exit 1
  umask 111
  python3 - <<'PY'
import os
import stat

for name, requested in [("note", 0o666), ("tool", 0o777), ("private", 0o600)]:
    fd = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL, requested)
    os.close(fd)
    actual = stat.S_IMODE(os.stat(name).st_mode)
    print(f"{name}: requested {requested:o}, observed {actual:o}")
PY
)
```

Without a default ACL, expect note 666, tool 666 and private 600. Only tool requested execute bits. To replay, change 111 to 027 and predict 640, 750 and 600 before you check. The private request stays private in either round.
