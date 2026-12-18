# Who can read the handoff?

Score one point for the answer and one for the observation that supports it.

1. A shell uses 027 and creates a regular note with requested mode 666. Can the owning group write it?
2. A technician switches to 077, then appends to an existing note with mode 644. What mode should stat show?
3. A file has mode 640. A teammate belongs to its group but cannot open it by path. Its parent directory is owned by another account and has mode 700. Which permission check explains the failure?

<details><summary>Check the tickets</summary>

1. No. The note becomes 640. Group read remains, and group write was masked.
2. Expect 644. Appending reuses the existing file. Use chmod if a change to its existing mode is required.
3. The teammate lacks search permission on the parent directory under ordinary mode-bit checks. Inspect permissions along the path before changing the file.

</details>

Assume no additional ACLs or special privileges. [Test the first two ideas](../labs/mask-scope.md).

## Play ticket three from the terminal

[Take the owner’s version](locked-note/README.md). You can reproduce the directory check without creating a second account. Watch the first digit in this version. In the teammate scenario above, check which class applies separately for the directory and the file.
