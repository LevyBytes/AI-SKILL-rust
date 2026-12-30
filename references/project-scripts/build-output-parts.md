# What `clean_builds.py` takes for build output, and what it leaves alone

The rules behind [the list](old-build-output.md) and [the deletion](build-output-deletion.md). Read them before you delete a part you do not know, or when a folder you expected is missing from the list.

## Which folders are build folders

The name says nothing. A build folder can be called `target`, `build`, `artifacts` or anything else, and an ordinary folder can be called `target`. The script goes by files that Cargo writes:

- `.rustc_info.json` at the top, which only Cargo makes, or
- a `CACHEDIR.TAG` file together with a profile folder that holds one of Cargo's lock files: `.cargo-lock`, `.cargo-build-lock` or `.cargo-artifact-lock`.

`CACHEDIR.TAG` alone is not enough. Cargo's download caches carry one, and so do the caches of other programs. The other way round, Cargo writes none into a folder that existed before the first build.

Both of Cargo's folder layouts are known, the one before 1.100 and the [newer one](../cargo/cargo-reference/build-cache.md), and so is a separate folder for intermediate files (`build.build-dir`). A build folder inside another one, such as `target/llvm-cov-target`, gets its own entry.

## The parts

| Part | What it is | After deleting it |
| --- | --- | --- |
| `debug` | Output of `cargo build`, `check`, `test` and `run`, usually the largest part | The next build compiles all dependencies again. |
| `release` | Output with `--release`, and of `cargo bench` | The same, and the finished programs in it are gone. |
| Another name | A profile from `Cargo.toml`, such as `ci` | The same for that profile. |
| `incremental` | The compiler's caches for your own packages, inside a profile folder | Changed packages are compiled in full once. |
| `doc` | Pages from `cargo doc` | `cargo doc` makes them again. |
| `package` | `.crate` files from `cargo package` and `cargo publish` | `cargo package` makes them again. |
| `cargo-timings` | Reports of `--timings` | They are gone. Each belongs to one build. |
| `flycheck` | What rust-analyzer kept of its checks | rust-analyzer writes it again. |
| `rust-check`, `revert-check` | Logs of [`rust_check.py`](check-rounds.md) and [`revert_check.py`](test-that-guards-a-fix.md) | The logs of earlier checks are gone. |
| `tmp` | A folder that Cargo gives to integration tests (`CARGO_TARGET_TMPDIR`) | It depends on the tests. Look into it first. |

A profile loses only what Cargo made in it. The other parts go with everything in them, so keep nothing of your own in `doc` or `package`.

Output for one target triple lies one folder deeper, such as `wasm32-unknown-unknown/release`.

`--part all` covers all of these but `tmp`, because Cargo only makes that folder and the project's own tests fill it. Name it to include it: `--part all,tmp`.

The folder of a profile stays, with nothing but [Cargo's empty lock files](build-output-deletion.md#while-cargo-is-busy), and so does the build folder with Cargo's small note files. The next build uses them again.

## What stays

- **Anything beside the parts** in a build folder: databases, reports, downloaded models, `criterion` results.
- **In a profile folder, everything but Cargo's own output:** the folders `build`, `deps`, `examples`, `incremental` and `.fingerprint`, and the finished files. A finished file has a `.d` file of exactly the same name beside it or is a second name of a file in one of those folders. What the compiler adds to it goes too, such as `planner_cli.pdb` for `planner-cli.exe`. So a program's own data beside it stays, and so do installers in `release/bundle` and libraries that a build script copied there. Any other `.d` file stays too.
- **Files with a name of their own in Cargo's folders.** Cargo and the compiler give almost every name there a mark, such as `planner-0123456789abcdef.rlib`. A file or folder without such a mark, and without a `.d` file of the same name in `deps` or `examples`, was put there by someone else. Inside a folder that Cargo named, everything goes: build scripts write files with any name there.
- **Folders with a usual name but without the usual content.** A `doc` folder counts only with the files that rustdoc writes, `package` only with a `.crate` file, and so on. In a project that builds into its own folder, `tmp` is never a part.

A later version of Cargo may add a folder that the script does not know. It then stays and is reported; nothing is lost by that.

## Links

- A link or a junction is deleted as a link. What it leads to is not touched, and the search does not go through it. When a folder is replaced by a link while the script runs, nothing behind that link is deleted.
- **Hard links** are several names of one file. When a build linked one of your files into its output, deleting that name leaves your file as it is. The script never changes a file's attributes when the file has a name outside the part.

## What it cannot see

- **Programs that run on macOS.** The script does not look for them there, and it is tested on Windows and Linux only. A program goes on running on macOS when its file is deleted.
- **A library that another program has loaded.** On Windows the file then refuses to go, and the script reports it.
- **Builds on another computer** that uses the same network folder, when the file system does not pass on locks.
- **Whether you still need a program.** It names the finished programs and leaves that to you.
