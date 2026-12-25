# `--remap-path-prefix` and `--remap-path-scope`: remap source paths in output

## `--remap-path-prefix`: remap source paths in output

Remap source path prefixes in all output, including compiler diagnostics,
debug information, macro expansions, etc. It takes a value of the form `FROM=TO`
where a path prefix equal to `FROM` is rewritten to the value `TO`. This flag may be
specified multiple times.

Refer to the [Remap source paths](../remap-source-paths/remap-path-prefix.md) section of this book for
further details and explanation.

## `--remap-path-scope`: remap source paths in output

Defines which scopes of paths should be remapped by `--remap-path-prefix`.

Refer to the [Remap source paths](../remap-source-paths/remap-path-prefix.md) section of this book for
further details and explanation.

Source: [`command-line-arguments`](https://doc.rust-lang.org/1.100.1/rustc/command-line-arguments.html#--remap-path-prefix-remap-source-paths-in-output).
