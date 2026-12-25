# Supported debuggers: LLDB's Rust expression parser

## Rust expression parser

This expression parser is written in C++.
It is a type of [Recursive Descent parser](https://en.wikipedia.org/wiki/Recursive_descent_parser).
It implements slightly less of the Rust language than GDB.
LLDB has Rust-like value and type output.

## Developer notes

* LLDB has a plugin architecture but that does not work for language support.
* GDB generally works better on Linux.

Source: [`debugging-support-in-rustc`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debugging-support-in-rustc.md#lldb).
