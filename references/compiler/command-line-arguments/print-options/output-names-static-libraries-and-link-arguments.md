# `--print crate-name`, `file-names`, `native-static-libs` and `link-args`: what one compilation writes and links

## `crate-name`

The name of the crate.

Generally coming from either from the `#![crate_name = "..."]` attribute,
[`--crate-name` flag](../crate-type-crate-name-and-edition.md) or the filename.

Example:

```bash
$ rustc --print crate-name --crate-name my_crate a.rs
my_crate
```

## `file-names`

The names of the files created by the `link` emit kind.

## `native-static-libs`

This may be used when creating a `staticlib` crate type.

If this is the only flag, it will perform a full compilation and include a diagnostic note
that indicates the linker flags to use when linking the resulting static library.

The note starts with the text `native-static-libs:` to make it easier to fetch the output.

Example:

```bash
$ rustc --print native-static-libs --crate-type staticlib a.rs
note: link against the following native artifacts when linking against this static library. The order and any duplication can be significant on some platforms.

note: native-static-libs: -lgcc_s -lutil [REDACTED] -lpthread -lm -ldl -lc
```

## `link-args`

This flag does not disable the `--emit` step. This can be useful when debugging linker options.

When linking, this flag causes `rustc` to print the full linker invocation in a human-readable
form. The exact format of this debugging output is not a stable guarantee, other than that it
will include the linker executable and the text of each command-line argument passed to the
linker.

Source: [`print-options`](https://doc.rust-lang.org/1.100.1/rustc/command-line-arguments/print-options.html#crate-name).
