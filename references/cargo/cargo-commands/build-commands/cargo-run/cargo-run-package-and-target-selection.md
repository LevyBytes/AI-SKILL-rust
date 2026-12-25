# `cargo run`: choosing the package and target with `-p`, `--bin` and `--example`

## Package Selection

[Which package is selected by default, and the `-p` flag](../../report-commands/cargo-report-future-incompatibilities-selection.md#package-selection).

**`-p` *spec***, **`--package` *spec***

The package to run. See [cargo-pkgid(1)](../../manifest-commands/cargo-pkgid-command.md) for the SPEC
format.

## Target Selection

When no target selection options are given, `cargo run` will run the binary
target. If there are multiple binary targets, you must pass a target flag to
choose one. Or, the `default-run` field may be specified in the `[package]`
section of `Cargo.toml` to choose the name of the binary to run by default.

**`--bin` *name***

Run the specified binary.

**`--example` *name***

Run the specified example.

Source: [`cargo-run`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-run.html#package-selection).
