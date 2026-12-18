# What changed at the rack?

[Start the ticket](README.md) first. Run each fix inside its own fresh round. The commands below use the game variable from setup.

## List round

```bash
chmod u+x rack
stat -c '%A %a %n' rack rack/note
cat rack/note
bash "$game" check
```

The directory moves from 400 to 500. The owner keeps read (4) and gains search (1). The file already had read permission. You should see the following.

```text
dr-x------ 500 rack
-r-------- 400 rack/note
Rack 6: replace the blue cable after lunch.
```

If you tried 700, you can read the message and still score 3/4. The extra write bit lets you change directory entries. You could even remove the read-only note. Take away that bit with `chmod u-w rack` and check again.

## Known round

```bash
chmod u+r rack
ls -1U --color=never rack
bash "$game" check
```

Search alone let you follow the exact name. Adding read lets you discover names too. The same final mode, 500, solves both tickets. The missing permission was different.

## Double round

```bash
chmod 500 rack
stat -c '%a %n' rack rack/note
bash "$game" check
chmod 400 rack/note
cat rack/note
bash "$game" check
```

At 2/4 you can finally inspect the file. Its mode is 0. You can see who owns it and still have no access to its contents. The second change gives only the owner read permission. All three rounds should now make sense at 4/4.

[Return for cleanup](README.md#reset-and-cleanup)
