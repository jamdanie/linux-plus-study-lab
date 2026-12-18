# Chapter 14. Who can read the next shift’s report?

Two technicians run the same command to create a rack note. One gets mode 644 and the other gets 600. Both own their files. Before editing either file, compare the creation masks in the two shells.

| Term | What it means | When to check it |
| --- | --- | --- |
| Requested mode | The permission bits a program asks for during creation | A shell normally requests 666 for a new redirected file. A plain mkdir usually requests 777. |
| umask | Bits the process clears from that request | Read it in the shell that will launch the program. Child processes inherit it. |
| chmod | An operation that changes an existing object’s permission bits | Use it when the file already exists and the required change is known. |
| Directory search | The x permission on a directory lets a user traverse it by name | A group-readable file can still be inaccessible through a private parent directory. |

Read octal digits left to right as owner, group and others. Within each digit, read is 4, write is 2 and execute or search is 1. A 027 mask clears group write and every permission for others. A typical new report becomes 640. A typical new directory becomes 750. This model assumes the parent has no default access control list (ACL). A default ACL changes how Linux derives the initial mode.

[Predict the bits](../visual/mask-board.md) · [Watch the shell create files](../labs/mask-scope.md) · [Play the handoff tickets](../games/mask-shift.md) · [Linux umask manual](https://man7.org/linux/man-pages/man2/umask.2.html)

[Review Chapter 14](../review/README.md#creation-mask-review) · [Terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_14`

## The note is 400. So why can’t I read it?

Imagine your teammate checks the file for you. You own it. The first digit says you can read it. You try again and get the same error. Both observations can be true.

Say the path out loud, one piece at a time. “Go through rack. Open note.” Linux can stop at either step. Changing your creation mask won’t help with either existing object.

[Try the failure yourself](../games/locked-note/README.md). When you finish, explain how knowing the filename can let you read a message you can’t find by browsing.
