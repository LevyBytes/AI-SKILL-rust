# `std::ascii` module

Module `std::ascii`. Stable since 1.0.0.

Operations on ASCII strings and characters.

Most string operations in Rust act on UTF-8 strings. However, at times it
makes more sense to only consider the ASCII character set for a specific
operation.

The [`AsciiExt`](ascii-ext-trait/ascii-ext-trait-and-owned.md) trait provides methods that allow for character
operations that only act on the ASCII subset and leave non-ASCII characters
alone.

The [`escape_default`](../core/ascii-module.md) function provides an iterator over the bytes of an
escaped version of the character given.

Source: [`ascii.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ascii.rs).
