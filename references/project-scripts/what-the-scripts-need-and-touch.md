# What the project scripts need, start and write

The scripts need Python 3.10 or newer and use only its standard library. All of them except `apply_edits.py` need `cargo` on the PATH. They run only when you or your agent start one. Where the command `python` does not exist, as on many Linux systems, write `python3`.

| Script | Programs it starts | Files it writes |
| --- | --- | --- |
| `rust_check.py` | `cargo`, and through it the project's build scripts, procedural macros and tests. `taskkill` on Windows, when `--timeout` ends a run. With `--wsl`, `wsl.exe`, which starts the script again in Linux. | cargo's own target folder, and logs in its `rust-check` folder or in `--log-dir`. It keeps the last 20 runs in `rust-check`. |
| `apply_edits.py` | None. | The files that the edits name, inside `--root`. |
| `crate_source.py` | `cargo metadata --frozen` and `cargo -vV`, which only read. | None. |
| `revert_check.py` | The same as `rust_check.py`. | The files that the edits name, for the length of one test run. Copies and logs in the `revert-check` folder of the target folder. |

`cargo_runs.py` holds the code that the other scripts share. It has no command line.

## Network

The scripts open no connection themselves. cargo downloads missing dependencies as it always does, unless you pass `--offline`. In a project with a `rust-toolchain.toml`, rustup can download the toolchain it names, as with any cargo command.

## Untrusted projects

Building or testing a project runs its code: build scripts, procedural macros and tests can do anything your account can do. `rust_check.py` and `revert_check.py` do not change that. Use them only on projects whose code you would build yourself.

## Tests

The tests make small crates without dependencies in a temporary folder and run cargo on them. Tests that need cargo are skipped when it is missing.

```sh
python -m unittest discover -s <skill>/scripts/tests
```

`<skill>` is the folder that holds this skill's `SKILL.md`.
