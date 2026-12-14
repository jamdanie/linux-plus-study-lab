# Chapter 17. Which report can the next shift trust?

The collector has three files named a.txt, b.txt and c.txt. One lists the wrong switch port. Two display the same text. A trusted record of the original file lets you compare their exact bytes before choosing a copy.

| Keyword | What it means | When to use it |
| --- | --- | --- |
| SHA-256 | Secure Hash Algorithm with a 256-bit result | Compare the digest of a candidate with an approved reference |
| Digest | A value calculated from the file’s bytes | Look for a complete match across all 64 hexadecimal characters |
| Manifest | A list of expected digests and filenames | Run `sha256sum -c` to verify named files |
| Integrity | Confidence that the expected data remains intact | Verify a recovered copy before handing it back |
| Authenticity | Confidence in the source of the data | Check how the reference was obtained or verify a trusted signature |

Renaming a file preserves its contents. Adding a newline changes them. A mismatch tells you to investigate the difference. It cannot tell you whether a person edited the file, an export changed line endings or the transfer was incomplete.

[See the decision tree](../visual/digest-board.md) · [Try the newline lab](../labs/invisible-byte.md) · [Play Checksum shift](../games/checksum-shift/README.md) · [Book contents](../README.md)

[Review Chapter 17](../review/README.md#checksum-shift-review) · [Terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_17`

## What if both backups pass their own checks?

[Compare a complete older export with a damaged current one](20-backup-triage.md). Explain which question requires an approved change record and which question a compression test can answer.
