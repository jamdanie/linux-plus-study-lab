# Chapter 9. Where did this command come from?

A teammate wants the same diagnostic tool you used yesterday. You know the command, but the installer wants a package name. Are they the same? Sometimes. You can ask Ubuntu instead of guessing.

First, find the package that supplied a command you already have. Then preview what the package manager would install for a new tool.

| Term | Meaning | Use it when |
| --- | --- | --- |
| Package | A unit of software with a name, version and installation metadata. One package can supply many commands. | You need to identify or update the software that supplied a file. |
| Repository | A source of packages and metadata for a distribution. | You need to know where the package manager gets candidates. |
| Package index | A local copy of information about available packages. | You want to look up a candidate. An old index can show stale versions. |
| Dependency | Another package or capability required by a package. | An install preview lists additional software you never explicitly requested. |
| Installed version | The version recorded in the local package database. | You need evidence about the machine in front of you. |
| Candidate version | The version APT would ordinarily select under current policy. | You need to predict a change before requesting it. |

On Ubuntu and Debian, dpkg tracks local package state. APT uses repository metadata to choose versions and resolve dependencies. Running `apt update` refreshes the index. Applying available package upgrades is a separate operation.

1. [Find the owner of a command](../labs/trace-dpkg-query.md).
2. [Preview an installation](../labs/package-preview.md).
3. [Solve the dependency puzzle](../visual/package-map.md) and [close three package tickets](../games/package-desk.md).

This chapter covers part of Linux+ XK0-006 objective 2.4, managing software. [Objective tracker](../objectives.md) · [Table of contents](../README.md)

[Review Chapter 9](../review/README.md#package-review) · [Terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_09`
