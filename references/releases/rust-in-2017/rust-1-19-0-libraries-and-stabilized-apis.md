# Rust 1.19.0 (2017-07-20): Libraries and Stabilized APIs

## Libraries

- [`String` now implements `FromIterator<Cow<'a, str>>` and
  `Extend<Cow<'a, str>>`](https://github.com/rust-lang/rust/pull/41449)
- [`Vec` now implements `From<&mut [T]>`](https://github.com/rust-lang/rust/pull/41530)
- [`Box<[u8]>` now implements `From<Box<str>>`](https://github.com/rust-lang/rust/pull/41258)
- [`SplitWhitespace` now implements `Clone`](https://github.com/rust-lang/rust/pull/41659)
- [`[u8]::reverse` is now 5x faster and `[u16]::reverse` is now
  1.5x faster](https://github.com/rust-lang/rust/pull/41764)
- [`eprint!` and `eprintln!` macros added to prelude.](https://github.com/rust-lang/rust/pull/41192) Same as the `print!`
  macros, but for printing to stderr.

## Stabilized APIs

- [`OsString::shrink_to_fit`](../../std/ffi/os-str/os-string-struct/shrink-to-fit-and-shrink-to.md#shrink_to_fit)
- [`cmp::Reverse`](../../core/cmp/reverse-struct.md)
- [`Command::envs`](../../std/process/command-struct/env-and-envs.md#envs)
- [`thread::ThreadId`](../../std/thread/thread-id-struct.md)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
