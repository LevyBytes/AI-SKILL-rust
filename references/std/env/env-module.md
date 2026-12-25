# `std::env` module

Module `std::env`. Stable since 1.0.0.

Inspection and manipulation of the process's environment.

This module contains functions to inspect various aspects such as
environment variables, process arguments, the current directory, and various
other important directories.

There are several functions and structs in this module that have a
counterpart ending in `os`. Those ending in `os` will return an [`OsString`](../ffi/os-str/os-string-struct/os-string-struct.md)
and those without will return a [`String`](../../alloc/string/string-struct/string-struct.md).

Source: [`env.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/env.rs).
