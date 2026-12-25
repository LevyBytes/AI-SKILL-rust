# `clippy::cargo_common_metadata` (cargo)

Group: `clippy::cargo`. Default level: allow. Added in: 1.32.0.

Message: common metadata is defined in `Cargo.toml`

## What it does

Checks to see if common metadata is defined in
`Cargo.toml`. See: <https://rust-lang.github.io/api-guidelines/documentation.html#cargotoml-includes-all-common-metadata-c-metadata>

## Why is this bad?

It will be more difficult for users to discover the
purpose of the crate, and key information related to it.

## Example

```toml
# This `Cargo.toml` is missing a description field:
[package]
name = "clippy"
version = "0.0.212"
repository = "https://github.com/rust-lang/rust-clippy"
license = "MIT OR Apache-2.0"
keywords = ["clippy", "lint", "plugin"]
categories = ["development-tools", "development-tools::cargo-plugins"]
```

Should include a description field like:

```toml
# This `Cargo.toml` includes all common metadata
[package]
name = "clippy"
version = "0.0.212"
description = "A bunch of helpful lints to avoid common pitfalls in Rust"
repository = "https://github.com/rust-lang/rust-clippy"
license = "MIT OR Apache-2.0"
keywords = ["clippy", "lint", "plugin"]
categories = ["development-tools", "development-tools::cargo-plugins"]
```

## Configuration

- [`cargo-ignore-publish`](../../configuration/lint-configuration/package-and-dotfile-options.md#cargo-ignore-publish): For internal testing only, ignores the current `publish` settings in the Cargo manifest. (default: `false`)

Source: [`cargo/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/cargo/mod.rs#L16).
