# `cargo run` command: synopsis, description and examples

## NAME

cargo-run --- Run the current package

## SYNOPSIS

`cargo run` [_options_] [`--` _args_]

## DESCRIPTION

Run a binary or example of the local package.

All the arguments following the two dashes (`--`) are passed to the binary to
run. If you're passing arguments to both Cargo and the binary, the ones after
`--` go to the binary, the ones before go to Cargo.

Unlike [cargo-test(1)](../cargo-test/cargo-test-description.md) and [cargo-bench(1)](../cargo-bench/cargo-bench-description.md), `cargo run` sets the 
working directory of the binary executed to the current working directory, same 
as if it was executed in the shell directly.

## ENVIRONMENT

See [the reference](../../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Build the local package and run its main target (assuming only one binary):

   ```
   cargo run
   ```

2. Run an example with extra arguments:

   ```
   cargo run --example exname -- --exoption exarg1 exarg2
   ```

## SEE ALSO

[cargo(1)](../../general-commands/cargo-description.md), [cargo-build(1)](../cargo-build/cargo-build-description.md)

Source: [`cargo-run`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-run.html).
