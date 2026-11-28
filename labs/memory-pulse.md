# Watch one process use RAM

Open Bash in a [free Ubuntu playground](https://killercoda.com/playgrounds/scenario/ubuntu) with Python 3. This starts one small process and waits for it to exit. Run the whole block together.

```bash
python3 -u -c 'import os, time
def sample(label):
    with open("/proc/self/status") as info:
        rss = next(line.strip() for line in info if line.startswith("VmRSS:"))
    print(label, os.getpid(), rss)
sample("before")
block = bytearray(8 * 1024 * 1024)
for offset in range(0, len(block), 4096):
    block[offset] = 1
sample("holding")
time.sleep(1)'
```

Both lines should show the same process ID. Subtract the first VmRSS reading from the second. The increase should be roughly 8 MiB, with variation from the runtime and kernel accounting. The process exits after the second sample and Linux releases its allocation. A single rise during deliberate work is expected. To investigate a suspected leak, compare readings across repeated equivalent workloads and idle periods.

For a portfolio note, record your two actual readings, the difference, and why you expected the second one to increase.
