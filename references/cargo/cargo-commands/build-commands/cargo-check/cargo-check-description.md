# `cargo check` command: synopsis, description and examples

## NAME

cargo-check --- Check the current package

## SYNOPSIS

`cargo check` [_options_]

## DESCRIPTION

Check a local package and all of its dependencies for errors. This will
essentially compile the packages without performing the final step of code
generation, which is faster than running `cargo build`. The compiler will save
metadata files to disk so that future runs will reuse them if the source has
not been modified. Some diagnostics and errors are only emitted during code
generation, so they inherently won't be reported with `cargo check`.

## ENVIRONMENT

See [the reference](../../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Check the local package for errors:

   ```
   cargo check
   ```

2. Check all targets, including unit tests:

   ```
   cargo check --all-targets --profile=test
   ```

## SEE ALSO

[cargo(1)](../../general-commands/cargo-description.md), [cargo-build(1)](../cargo-build/cargo-build-description.md)

Source: [`cargo-check`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-check.html).
