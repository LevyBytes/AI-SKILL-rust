# `cargo doc` command: synopsis, description and examples

## NAME

cargo-doc --- Build a package's documentation

## SYNOPSIS

`cargo doc` [_options_]

## DESCRIPTION

Build the documentation for the local package and all dependencies. The output
is placed in `target/doc` in rustdoc's usual format.

**Note:** Documentation generation is cumulative: existing doc files in the target directory are preserved across different `cargo doc` invocations. To remove existing generated docs, pass `--doc` to [cargo-clean(1)](../cargo-clean-command.md).

## ENVIRONMENT

See [the reference](../../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Build the local package documentation and its dependencies and output to
   `target/doc`.

   ```
   cargo doc
   ```

## SEE ALSO

[cargo(1)](../../general-commands/cargo-description.md), [cargo-rustdoc(1)](../cargo-rustdoc/cargo-rustdoc-description.md), [rustdoc(1)](../../../../rustdoc/what-is-rustdoc/first-run-on-a-crate.md)

Source: [`cargo-doc`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-doc.html).
