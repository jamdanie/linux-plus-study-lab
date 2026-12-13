# Chapter 16. Why can I see a file that will not open?

A technician lists a directory and sees current. Opening it fails. Both observations can be accurate because the directory entry can be a symbolic link whose target has disappeared.

| Term | What it means | How to check |
| --- | --- | --- |
| Symbolic link | A file that holds a path to another location | Use readlink to print the stored path |
| Dangling link | A symbolic link whose path no longer resolves | Compare test -L with test -e on a path you can traverse |
| Relative target | A path interpreted from the directory containing the link | Start there and follow each component |
| Hard link | Another directory entry for the same underlying file | Compare device and inode numbers with stat |

Copying the approved report into current would make it readable today. The next edit to approved.txt could leave the copy stale. A link lets readers follow the target as its contents change.

[Play the repair game](../games/broken-report/README.md) · [Compare a copy with a link](../labs/report-copy.md) · [GNU ln manual](https://www.gnu.org/software/coreutils/manual/html_node/ln-invocation.html)

[Review Chapter 16](../review/README.md#broken-report-review) · [Terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_16`
