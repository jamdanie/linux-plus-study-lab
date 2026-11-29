# Who installed this file?

Open Bash on Debian or Ubuntu. Run the three commands together. They read the local package database.

```bash
command -v dpkg-query
dpkg-query -S /usr/bin/dpkg-query
dpkg-query -W -f='${binary:Package}\t${Version}\n' dpkg
```

The first line asks the shell where it finds the command. The second searches for the owner of the given path. Expect `dpkg: /usr/bin/dpkg-query`. The last command prints the package name and the installed version. Versions vary by machine.

**Try another path.** Run `dpkg-query -L dpkg | head` and choose a regular file from the package listing. Use its listed spelling with `dpkg-query -S`. Local scripts can exist outside the package database, and directories can have multiple owners. A failed lookup alone does not establish that a file is missing.

For a portfolio capture, keep the executable path, owner and version on the same screen. [Continue to the install preview](package-preview.md).

If both queries return no matches in a stripped-down container, record that its local database could not establish ownership. Repeat on a full Debian or Ubuntu VM for the expected result.
