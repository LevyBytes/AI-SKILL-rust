# Check rounds with `rust_check.py`

Run this script instead of typing cargo commands with output filters. After `cargo test | tail`, the shell reports the exit code of `tail`, so a failed check looks like a success. The script takes each result from cargo itself, keeps the whole output in a log, and prints only what matters.

Start it in the project's folder, or name that folder with `--project`. `<skill>` stands for the folder that holds this skill's `SKILL.md`:

```sh
python <skill>/scripts/rust_check.py
```

Without arguments it runs `fmt`, `clippy` and `test` on the whole workspace:

```text
checking /home/me/kaizen_planner, 3 packages
fmt     passed     0.4 s
clippy  passed     3.1 s  1 warning
test    FAILED    12.0 s  41 passed, 1 failed, 2 ignored

== clippy
warning: unused variable: `day`
 --> src/lib.rs:4:9

== test
test plan::tests::skips_holidays
thread 'plan::tests::skips_holidays' panicked at src/plan.rs:88:9:
assertion `left == right` failed
  left: 3
 right: 4

logs: /home/me/kaizen_planner/target/rust-check/20261225-114500-4312
RESULT: FAILED (test)
```

The exit status is 0 when every step passed, 1 when a step failed, and 2 when there is no result. That is so when the checks could not run, and also when a [revert check](test-that-guards-a-fix.md) had taken a fix out of the code at the same time, so that the round would be about other code. Run the round again when the revert check has ended.

## Steps

| Step | What it runs |
| --- | --- |
| `fmt` | `cargo fmt --check` for the workspace's own packages. It changes no file; run `cargo fmt` to format. |
| `check`, `clippy` | The cargo command with `--all-targets`, so tests and examples are checked too. |
| `build` | `cargo build`. It lists each program it made, with its size. |
| `test` | `cargo test --no-fail-fast`. It goes on after a failed test program, so the totals are complete. |
| `doc` | `cargo doc --no-deps`. |

Every named step runs even when an earlier one failed. `--fail-fast` stops at the first failure. Warnings from the compiler, Clippy and cargo are shown and do not fail a step; with `--deny-warnings` they do.

## Choose what to run

| Goal | Command after `rust_check.py` |
| --- | --- |
| Lint and test one package | `clippy test -p planner` |
| Tests whose name contains a text | `test --filter holidays` |
| Only the library's unit tests, or one file in `tests/` | `test --lib`, or `test --test import` |
| Arguments for the test programs | `test -- --ignored --test-threads=1` |
| Find a test that fails now and then | `test --filter sync --repeat 20` |
| Stop a run that hangs | `test --timeout 300` |
| Features, target and profile | `build --release --features window --target x86_64-pc-windows-msvc` |
| Any other cargo option | `test --cargo-arg=--profile=ci` |

A filter that leaves no test to run fails the step, also one after `--`, because cargo itself would report success for zero tests. A test program with a `main` function of its own may print no totals; then its exit code decides, also about a name after `--` that no other program knows.

## Save a project's own arguments

A build with the wrong features can succeed and still be the wrong program. Keep such arguments in the project's `Cargo.toml`, in the `metadata` table that [Cargo leaves to external tools](../cargo/cargo-reference/workspaces/workspace-metadata.md):

```toml
[workspace.metadata.rust-check]
always = ["--locked"]
default = ["fmt", "clippy", "test", "--deny-warnings"]
window = ["build", "--release", "-p", "planner-app", "--features", "window"]
```

`always` is added to every run. `default` is used when you name no step and no set. Any other name is a set: `rust_check.py --set window`. Arguments that name no step get `fmt`, `clippy` and `test`. Each list can end with `--` and arguments for the test programs. A single package can use `[package.metadata.rust-check]`. Add this table only when the project's owner agrees to it.

## Check on Linux from Windows

```sh
python <skill>/scripts/rust_check.py --wsl Ubuntu-24.04
```

The same check runs in that WSL distribution, which needs Rust and Python. It uses a build folder of its own under `~/.cache/rust-scripts`, since Windows and Linux builds in one folder would undo each other. [`clean_builds.py`](old-build-output.md) finds and clears these too, when you run it inside WSL. `--wsl-user` names the Linux user. WSL's clock can run ahead of the Windows clock, which makes cargo take a file you just saved for an old one, so the script waits that moment out before it returns.
