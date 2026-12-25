# `cargo build` command: synopsis, description and examples

## NAME

cargo-build --- Compile the current package

## SYNOPSIS

`cargo build` [_options_]

## DESCRIPTION

Compile local packages and all of their dependencies.

## ENVIRONMENT

See [the reference](../../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Build the local package and all of its dependencies:

   ```
   cargo build
   ```

2. Build with optimizations:

   ```
   cargo build --release
   ```

## SEE ALSO

[cargo(1)](../../general-commands/cargo-description.md), [cargo-rustc(1)](../cargo-rustc/cargo-rustc-description.md)

Source: [`cargo-build`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-build.html).
