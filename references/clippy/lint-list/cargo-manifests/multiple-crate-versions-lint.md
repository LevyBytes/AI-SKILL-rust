# `clippy::multiple_crate_versions` (cargo)

Group: `clippy::cargo`. Default level: allow. Added in: pre 1.29.0.

Message: multiple versions of the same crate being used

## What it does

Checks to see if multiple versions of a crate are being
used.

## Why is this bad?

This bloats the size of targets, and can lead to
confusing error messages when structs or traits are used interchangeably
between different versions of a crate.

## Known problems

Because this can be caused purely by the dependencies
themselves, it's not always possible to fix this issue.
In those cases, you can allow that specific crate using
the `allowed-duplicate-crates` configuration option.

## Example

```toml
# This will pull in both winapi v0.3.x and v0.2.x, triggering a warning.
[dependencies]
ctrlc = "=3.1.0"
ansi_term = "=0.11.0"
```

## Configuration

- [`allowed-duplicate-crates`](../../configuration/lint-configuration/package-and-dotfile-options.md#allowed-duplicate-crates): A list of crate names to allow duplicates of (default: `[]`)

Source: [`cargo/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/cargo/mod.rs#L93).
