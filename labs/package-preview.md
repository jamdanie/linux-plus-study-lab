# What would installing tree change?

In a [free Ubuntu playground](https://killercoda.com/playgrounds/scenario/ubuntu), run the block as written. The simulation flag asks APT to calculate a transaction. It does not apply it.

```bash
apt-cache policy tree
apt-get -s install tree
apt-cache policy tree
```

Compare Installed and Candidate in the first output. In the preview, look for the summary and any lines beginning with Inst. Check Installed again after the preview.

| Your result | What it means |
| --- | --- |
| Installed is (none), candidate exists | The tool is available through the current index. After a successful preview, Installed should still read (none). |
| Already at the newest version | APT has no newer candidate selected for this package. A zero-change transaction is a valid result. |
| No candidate or unable to locate package | The current metadata cannot supply it. Record the result and use the offline exercise below. |

**Offline exercise.** A training capture says Installed: (none), Candidate: 2.1.0, then “1 newly installed” in a simulation. Which value should you put in an inventory of installed software? Record tree as absent. A proposed version belongs in the change plan.

[APT simulation reference](https://manpages.debian.org/stable/apt/apt-get.8.en.html)
