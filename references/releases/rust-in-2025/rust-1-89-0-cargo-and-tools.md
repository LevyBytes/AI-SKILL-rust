# Rust 1.89.0 (2025-08-07): Cargo and Rustdoc

## Cargo

- [`cargo fix` and `cargo clippy --fix` now default to the same Cargo target selection as other build commands.](https://github.com/rust-lang/cargo/pull/15192/) Previously it would apply to all targets (like binaries, examples, tests, etc.). The `--edition` flag still applies to all targets.
- [Stabilize doctest-xcompile.](https://github.com/rust-lang/cargo/pull/15462/) Doctests are now tested when cross-compiling. Just like other tests, it will use the [`runner` setting](../../cargo/cargo-reference/configuration/config-files-and-precedence.md) to run the tests. If you need to disable tests for a target, you can use the [ignore doctest attribute](../../rustdoc/how-to-write-documentation/documentation-tests/writing-a-doctest.md) to specify the targets to ignore.

## Rustdoc

- [On mobile, make the sidebar full width and linewrap](https://github.com/rust-lang/rust/pull/139831). This makes long section and item names much easier to deal with on mobile.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
