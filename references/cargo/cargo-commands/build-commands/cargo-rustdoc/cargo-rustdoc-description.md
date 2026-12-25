# `cargo rustdoc` command: synopsis, description and examples

## NAME

cargo-rustdoc --- Build a package's documentation, using specified custom flags

## SYNOPSIS

`cargo rustdoc` [_options_] [`--` _args_]

## DESCRIPTION

The specified target for the current package (or package specified by `-p` if
provided) will be documented with the specified _args_ being passed to the
final rustdoc invocation. Dependencies will not be documented as part of this
command. Note that rustdoc will still unconditionally receive arguments such
as `-L`, `--extern`, and `--crate-type`, and the specified _args_ will simply
be added to the rustdoc invocation.

See <https://doc.rust-lang.org/rustdoc/index.html> for documentation on rustdoc
flags.

This command requires that only one target is being compiled when additional
arguments are provided. If more than one target is available for the current
package the filters of `--lib`, `--bin`, etc, must be used to select which
target is compiled.

To pass flags to all rustdoc processes spawned by Cargo, use the
`RUSTDOCFLAGS` [environment variable](../../../cargo-reference/environment-variables/variables-cargo-reads.md)
or the `build.rustdocflags` [config value](../../../cargo-reference/configuration/config-files-and-precedence.md).

## ENVIRONMENT

See [the reference](../../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Build documentation with custom CSS included from a given file:

   ```
   cargo rustdoc --lib -- --extend-css extra.css
   ```

## SEE ALSO

[cargo(1)](../../general-commands/cargo-description.md), [cargo-doc(1)](../cargo-doc/cargo-doc-description.md), [rustdoc(1)](../../../../rustdoc/what-is-rustdoc/first-run-on-a-crate.md)

Source: [`cargo-rustdoc`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-rustdoc.html).
