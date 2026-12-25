# `--remap-path-prefix`

## `--remap-path-prefix`: remap source paths in output

This flag is the equivalent flag from `rustc`: `--remap-path-prefix`.

```bash
$ rustdoc src/lib.rs --remap-path-prefix="$PWD=/foo"
```

It permits remapping (as a best effort) source path prefixes in all output, including diagnostics,
debug information, macro expansions, generated documentation, etc. It takes a value of the
form `FROM=TO` where a path prefix equal to `FROM` is rewritten to the value `TO`.

Source: [`command-line-arguments`](https://doc.rust-lang.org/1.100.1/rustdoc/command-line-arguments.html#--remap-path-prefix-remap-source-paths-in-output).
