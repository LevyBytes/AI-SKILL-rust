# Stabilized compiler options: linker arguments, crate types, several targets, `check-cfg` and doctests

## extra-link-arg

The `extra-link-arg` feature to specify additional linker arguments in build
scripts has been stabilized in the 1.56 release. See the [build script
documentation](../../build-scripts/output-instructions/all-instructions-and-out-dir.md) for more
information on specifying extra linker arguments.

## multitarget

The `-Z multitarget` option has been stabilized in the 1.64 release.
See [`build.target`](../../configuration/compiler-settings/build-target.md) for more information about
setting the default [target platform tuples](../../../appendix-glossary/target-and-test-targets.md#target).

## crate-type

The `--crate-type` flag for `cargo rustc` has been stabilized in the 1.64
release. See the [`cargo rustc` documentation](../../../cargo-commands/build-commands/cargo-rustc/cargo-rustc-description.md)
for more information.

## check-cfg

The `-Z check-cfg` feature has been stabilized in the 1.80 release by making it the
default behavior.

See the [build script documentation](../../build-scripts/output-instructions/rustc-cfg-and-rustc-check-cfg.md) for information
about specifying custom cfgs.

## `doctest-in-workspace`

The `-Z doctest-in-workspace` option for `cargo test` has been stabilized and
enabled by default in the 1.72 release. See the
[`cargo test` documentation](../../../cargo-commands/build-commands/cargo-test/cargo-test-description.md#working-directory-of-tests)
for more information about the working directory for compiling and running tests.

## doctest-xcompile

Doctest cross-compiling is now unconditionally enabled starting in Rust 1.89. Running doctests with `cargo test` will now honor the `--target` flag.

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#extra-link-arg).
