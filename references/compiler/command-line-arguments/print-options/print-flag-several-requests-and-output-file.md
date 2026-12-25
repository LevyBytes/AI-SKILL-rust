# `--print`: print compiler information, with several print options or an output file

## `--print`: print compiler information

This flag will allow you to set print options.

## Print Options

All of these options are passed to `rustc` via the `--print` flag.

Those options prints out various information about the compiler. Multiple options can be
specified, and the information is printed in the order the options are specified.

Specifying an option will usually disable the [`--emit`](../emit-output-file-and-out-dir.md)
step and will only print the requested information.

A filepath may optionally be specified for each requested information kind, in the format
`--print KIND=PATH`, just like for `--emit`. When a path is specified, information will be
written there instead of to stdout.

Source: [`command-line-arguments`](https://doc.rust-lang.org/1.100.1/rustc/command-line-arguments.html), [`print-options`](https://doc.rust-lang.org/1.100.1/rustc/command-line-arguments/print-options.html).
