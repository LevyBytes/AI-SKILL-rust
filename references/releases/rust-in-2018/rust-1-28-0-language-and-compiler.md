# Rust 1.28.0 (2018-08-02): Language, Compiler and Misc

## Language

- [The `#[repr(transparent)]` attribute is now stable.](https://github.com/rust-lang/rust/pull/51562/) This attribute
  allows a Rust newtype wrapper (`struct NewType<T>(T);`) to be represented as
  the inner type across Foreign Function Interface (FFI) boundaries.
- [The keywords `pure`, `sizeof`, `alignof`, and `offsetof` have been unreserved
  and can now be used as identifiers.](https://github.com/rust-lang/rust/pull/51196/)
- [The `GlobalAlloc` trait and `#[global_allocator]` attribute are now
  stable.](https://github.com/rust-lang/rust/pull/51241/) This will allow users to specify a global allocator for
  their program.
- [Unit test functions marked with the `#[test]` attribute can now return
  `Result<(), E: Debug>` in addition to `()`.](https://github.com/rust-lang/rust/pull/51298/)
- [The `lifetime` specifier for `macro_rules!` is now stable.](https://github.com/rust-lang/rust/pull/50385/) This
  allows macros to easily target lifetimes.

## Compiler

- [The `s` and `z` optimisation levels are now stable.](https://github.com/rust-lang/rust/pull/50265/) These optimisations
  prioritise making smaller binary sizes. `z` is the same as `s` with the
  exception that it does not vectorise loops, which typically results in an even
  smaller binary.
- [The short error format is now stable.](https://github.com/rust-lang/rust/pull/49546/) Specified with
  `--error-format=short` this option will provide a more compressed output of
  rust error messages.
- [Added a lint warning when you have duplicated `macro_export`s.](https://github.com/rust-lang/rust/pull/50143/)
- [Reduced the number of allocations in the macro parser.](https://github.com/rust-lang/rust/pull/50855/) This can
  improve compile times of macro heavy crates on average by 5%.

## Misc

- [The `suggestion_applicability` field in `rustc`'s json output is now
  stable.](https://github.com/rust-lang/rust/pull/50486/) This will allow dev tools to check whether a code suggestion
  would apply to them.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
