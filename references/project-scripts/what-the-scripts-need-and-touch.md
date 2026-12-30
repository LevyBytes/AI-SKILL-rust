# What the project scripts need, start and write

The scripts need Python 3.10 or newer and use only its standard library. They need `cargo` on the PATH, except `apply_edits.py` and `revert_check.py --restore`, which puts files back even when cargo is missing or the project no longer loads. `clean_builds.py` only asks cargo where a project builds, and goes on without it. They run only when you or your agent start one. Where the command `python` does not exist, as on many Linux systems, write `python3`.

With `--wsl`, `rust_check.py` and `revert_check.py` use the `cargo` and the `python3` inside that Linux distribution. Windows then needs only Python.

| Script | Programs it starts | Files it writes |
| --- | --- | --- |
| `rust_check.py` | `cargo`, and through it the project's build scripts, procedural macros and tests. `taskkill` on Windows, when `--timeout` ends a run. With `--wsl`, `wsl.exe`, which starts the script again in Linux. | cargo's own target folder, `Cargo.lock` as with any cargo command, and logs in the target folder's `rust-check` folder or in `--log-dir`. It keeps the last 20 runs in `rust-check`, and any that has not ended. |
| `apply_edits.py` | None. | The files that the edits name, inside `--root`, and temporary files beside them while it works. |
| `crate_source.py` | `cargo metadata --frozen` and `cargo -vV`, which change nothing. Cargo itself can start a program that the project's configuration names, such as a `rustc` wrapper. | None. |
| `revert_check.py` | The same as `rust_check.py`. | The files that the edits name, until the test without the fix has ended. Copies of them in the folder `.revert-check` of the workspace. When the script is killed or cannot write a file, the files stay without the fix and the copies stay too: `revert_check.py --restore` [puts them back](test-that-guards-a-fix.md#your-files-are-safe). The target folder and `Cargo.lock` like `rust_check.py`, with its logs in `revert-check`. |
| `clean_builds.py` | `cargo metadata --no-deps`, for a folder given to `list` that holds a `Cargo.toml`. | `list` writes only the file named with `--save`, and never over one that is there. `delete` deletes [the build output that you name](build-output-parts.md), and holds Cargo's lock files meanwhile. |

`cargo_runs.py`, `project_hold.py`, `build_output.py` and `live_terminal.py` hold code that the other scripts use. They have no command line.

cargo creates `Cargo.lock` when it is missing and updates it when `Cargo.toml` asks for something else. With `--locked` it fails instead.

The log folder of each run holds an empty file `lock`. It is locked while the script runs, so that nothing deletes its logs meanwhile. On Windows, `cargo clean` stops at that file with an error; run it again when the check has ended.

## Network

The scripts open no connection themselves. cargo downloads missing dependencies as it always does, unless you pass `--offline`. In a project with a `rust-toolchain.toml`, rustup can download the toolchain it names, as with any cargo command.

## Untrusted projects

Building or testing a project runs its code: build scripts, procedural macros and tests can do anything your account can do. `rust_check.py` and `revert_check.py` do not change that. `crate_source.py` builds nothing, but it asks cargo about the project, and the project's `.cargo/config.toml` can name a program that cargo then starts. Use all three only on projects whose code you would build yourself. `clean_builds.py` asks cargo only about the folders you name; in what it finds below them it reads names, sizes and times.

## Tests

The tests make small crates without dependencies in a temporary folder and run cargo on them. Tests that need cargo are skipped when it is missing.

```sh
python -m unittest discover -s <skill>/scripts/tests
```

`<skill>` is the folder that holds this skill's `SKILL.md`.
