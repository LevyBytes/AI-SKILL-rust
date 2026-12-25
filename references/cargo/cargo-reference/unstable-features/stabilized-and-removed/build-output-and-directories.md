# Stabilized build output, reports and directories, and the removed `--build-plan`

## Compile progress

The compile-progress feature has been stabilized in the 1.30 release.
Progress bars are now enabled by default.
See [`term.progress`](../../configuration/term.md#termprogresswhen) for more information about
controlling this feature.

## cache-messages

Compiler message caching has been stabilized in the 1.40 release.
Compiler warnings are now cached by default and will be replayed automatically
when re-running Cargo.

## install-upgrade

The `install-upgrade` feature has been stabilized in the 1.41 release.
[`cargo install`](../../../cargo-commands/package-commands/cargo-install-description.md) will now automatically upgrade packages if they appear to be
out-of-date. See the [`cargo install`](../../../cargo-commands/package-commands/cargo-install-description.md) documentation for more information.

## crate-versions

The `-Z crate-versions` flag has been stabilized in the 1.47 release.
The crate version is now automatically included in the
[`cargo doc`](../../../cargo-commands/build-commands/cargo-doc/cargo-doc-description.md) documentation sidebar.

## Future incompat report

Support for generating a future-incompat report has been stabilized
in the 1.59 release. See the [future incompat report chapter](../../future-incompat-report.md)
for more information.

## timings

The `-Ztimings` option has been stabilized as `--timings` in the 1.60 release.
The timings output format option
(e.g., the `--timings=html` and the machine-readable `--timings=json` output)
has been removed in 1.94.0-nightly.

## terminal-width

The `-Z terminal-width` option has been stabilized in the 1.68 release.
The terminal width is always passed to the compiler when running from a
terminal where Cargo can automatically detect the width.

## keep-going

The `--keep-going` option has been stabilized in the 1.74 release. See the
[`--keep-going` flag](../../../cargo-commands/build-commands/cargo-build/cargo-build-compilation-options.md)
in `cargo build` as an example for more details.

## Automatic garbage collection

Support for automatically deleting old files was stabilized in Rust 1.88.
More information can be found in the [config chapter](../../configuration/cache-auto-clean.md).

## build-dir

Support for `build.build-dir` was stabilized in the 1.91 release.
See the [config documentation](../../configuration/compiler-settings/build-target-dir-and-build-dir.md#buildbuild-dir) for information about changing the build-dir

## Build-plan

The `--build-plan` argument for the `build` command has been removed in 1.93.0-nightly.
See <https://github.com/rust-lang/cargo/issues/7614> for the reason for its removal.

## build-dir-new-layout

The new build-dir filesystem layout was stabilized in the 1.100.0 release.

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#compile-progress).
