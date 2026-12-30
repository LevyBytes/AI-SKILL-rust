# Delete build output with `clean_builds.py delete` and stop it with any key

[List the build output](old-build-output.md) first. Then name the parts to delete, or give the saved list. Run it in a terminal window yourself:

```sh
python <skill>/scripts/clean_builds.py delete ~/projects/kaizen_planner/target/debug
python <skill>/scripts/clean_builds.py delete --from builds.txt
```

Deleting takes exact parts only. There is no way to search and delete in one command, so nothing goes that nobody has seen. A name that is no part of a Rust build folder stops the whole command before anything is deleted, because then the list may be wrong. A whole build folder such as `target` is refused too, with the names of its parts. A part that is gone already, or empty, is only mentioned, so you can give the same list again.

The files do not go to a recycle bin. They come back only by building again.

## What you see

```text
/home/me/projects/kaizen_planner/target/debug
  31.4 GB in 14,625 files, last written 5 days ago
  finished programs that go too: planner, planner-cli
  stays, not made by Cargo: notes.db (4.0 MB)

DELETING 31.4 GB in 1 folder for good, without the recycle bin. Press any key to stop.
/home/me/projects/kaizen_planner/target/debug/build/serde/1f0c5a3b9d2e4f67/fingerprint/lib-serde
/home/me/projects/kaizen_planner/target/debug/build/serde/1f0c5a3b9d2e4f67/out/libserde.rlib
[=========>..............]  40%  6,150 of 15,001 items  under 1 min left  18.2 GB left  folder 1 of 1  any key stops
```

1. **The review** shows each part again as it is now, with what stays and what is skipped.
2. **Each item** is named just before it is deleted, files first and then the empty folders. The names above the line are what is gone, except where `NOT DELETED` and a reason follow. The folder of a profile, such as `target/debug`, stays with Cargo's lock files, which are empty.
3. **The progress line** stays at the bottom. It shows how much is done and left, and roughly how long that takes.
4. **The end** says how much was deleted, how much space the disk had before and has now, and what is still there and why.

`--plain` prints only the names, without the line and without color. That suits screen readers. The script does the same by itself when its output goes to a file or another program, or when the variable `CI` is set. `NO_COLOR` keeps the line and drops the color.

## Stop it

Press any key, or Ctrl+C. The script looks for a key before every single item, and all the time while it reads folders, so it stops at once and in between two files, never in the middle of one. During the review it does not wait for a disk that no longer answers. Shift, Ctrl and Alt alone do not count.

After a stop, only what stands above the progress line is gone. The build folder still works: Cargo's own records are deleted first, so at the next build it sees what is missing and compiles that again. Give the same command again to finish.

Where no key press can arrive, the script refuses to delete anything: with redirected input, in the background, and so in most CI jobs and agent shells. An agent makes the list and hands you the command to run. Git Bash in its own window does not pass on single keys, so use PowerShell, cmd or Windows Terminal there.

## While Cargo is busy

During the deletion the script holds the same locks as Cargo. A build that you start meanwhile prints `Blocking waiting for file lock` and goes on when the part is done. A part that a build is using is skipped, and so is one from which a program is running. The logs in `rust-check` and `revert-check` are skipped as long as one of the scripts that write them is running.

That is also why the lock files stay. A waiting build has them open. Without them in the folder, the next build would not notice the waiting one, and both would write to the same files. The [list](old-build-output.md) leaves out a profile that holds nothing else.

## Results

| Exit status | Meaning |
| --- | --- |
| 0 | Everything you named is gone, apart from files that Cargo did not make and the lock files of a profile. |
| 1 | Something you named is still there. The end of the output says what and why. |
| 2 | Nothing was deleted: a wrong name, an unreadable list, or no way to stop it with a key. |
| 3 | You stopped it. |

## When something stays

| Message | What to do |
| --- | --- |
| `Cargo is working in it` | Wait for the build, or stop it. An editor with rust-analyzer builds after each save, so close the project there. |
| `a program is running from it` | End that program and run the command again. |
| `a check writes its logs there now` | Wait until that run of `rust_check.py` or `revert_check.py` has ended, and run the command again. In its first 5 seconds a run counts as running, also when it has ended already. |
| `NOT DELETED:` with the system's own reason, such as `Access is denied` | Another program has the file open, such as a debugger, a virus scanner, or a terminal that stands in that folder. Close it and run the command again. |
| `it is read-only, and the same file has another name outside this folder` | A build linked one of your own files into its output. Deleting this name would mean changing your file, so the script leaves it. |
| `a link has taken the place of this folder` | Someone or something put a link there while the script ran, and following it could delete files elsewhere. Find out what it was, then run the command again. |
| `it lies on a Windows drive` or `it lies in WSL` | Windows and WSL do not see each other's locks. Run the script on the side where the project is built. |
| `cannot be read` | Your account may not read the folder. Something else made it, such as a container or another user. |

## Compared with `cargo clean`

[`cargo clean`](../cargo/cargo-commands/build-commands/cargo-clean-command.md) empties the build folder of the one project it runs in, and `--profile` limits it to one profile. It is the quickest way when you are in that project and need no list. It does not find folders that an earlier setting left behind, names files only with `--dry-run --verbose`, and without options deletes the whole folder, also what Cargo did not make.
