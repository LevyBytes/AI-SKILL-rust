# `cargo rustc` command: synopsis, description and examples

## NAME

cargo-rustc --- Compile the current package, and pass extra options to the compiler

## SYNOPSIS

`cargo rustc` [_options_] [`--` _args_]

## DESCRIPTION

The specified target for the current package (or package specified by `-p` if
provided) will be compiled along with all of its dependencies. The specified
_args_ will all be passed to the final compiler invocation, not any of the
dependencies. Note that the compiler will still unconditionally receive
arguments such as `-L`, `--extern`, and `--crate-type`, and the specified
_args_ will simply be added to the compiler invocation.

See <https://doc.rust-lang.org/rustc/index.html> for documentation on rustc
flags.

This command requires that only one target is being compiled when additional
arguments are provided. If more than one target is available for the current
package the filters of `--lib`, `--bin`, etc, must be used to select which
target is compiled.

To pass flags to all compiler processes spawned by Cargo, use the `RUSTFLAGS`
[environment variable](../../../cargo-reference/environment-variables/variables-cargo-reads.md) or the
`build.rustflags` [config value](../../../cargo-reference/configuration/config-files-and-precedence.md).

## ENVIRONMENT

See [the reference](../../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Check if your package (not including dependencies) uses unsafe code:

   ```
   cargo rustc --lib -- -D unsafe-code
   ```

2. Try an experimental flag on the nightly compiler, such as this which prints
   the size of every type:

   ```
   cargo rustc --lib -- -Z print-type-sizes
   ```

3. Override `crate-type` field in Cargo.toml with command-line option:

   ```
   cargo rustc --lib --crate-type lib,cdylib
   ```

## SEE ALSO

[cargo(1)](../../general-commands/cargo-description.md), [cargo-build(1)](../cargo-build/cargo-build-description.md), [rustc(1)](../../../../compiler/what-is-rustc.md)

Source: [`cargo-rustc`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-rustc.html).
