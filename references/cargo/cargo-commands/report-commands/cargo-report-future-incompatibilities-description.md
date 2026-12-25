# `cargo report future-incompatibilities` command: synopsis, description and examples

## NAME

cargo-report-future-incompatibilities --- Reports any crates which will eventually stop compiling

## SYNOPSIS

`cargo report future-incompatibilities` [_options_]

## DESCRIPTION

Displays a report of future-incompatible warnings that were emitted during
previous builds.
These are warnings for changes that may become hard errors in the future,
causing dependencies to stop building in a future version of rustc.

For more, see the chapter on [Future incompat report](../../cargo-reference/future-incompat-report.md).

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Display the latest future-incompat report:

   ```
   cargo report future-incompat
   ```

2. Display the latest future-incompat report for a specific package:

   ```
   cargo report future-incompat --package my-dep@0.0.1
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-report(1)](cargo-report-description.md), [cargo-build(1)](../build-commands/cargo-build/cargo-build-description.md)

Source: [`cargo-report-future-incompatibilities`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-report-future-incompatibilities.html).
