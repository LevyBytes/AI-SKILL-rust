# Rust 1.21.0 (2017-10-12)

## Language

- [You can now use static references for literals.](https://github.com/rust-lang/rust/pull/43838)
  Example:
  ```rust
  fn main() {
      let x: &'static u32 = &0;
  }
  ```
- [Relaxed path syntax. Optional `::` before `<` is now allowed in all contexts.](https://github.com/rust-lang/rust/pull/43540)
  Example:
  ```rust
  my_macro!(Vec<i32>::new); // Always worked
  my_macro!(Vec::<i32>::new); // Now works
  ```

## Compiler

- [Upgraded jemalloc to 4.5.0](https://github.com/rust-lang/rust/pull/43911)
- [Enabled unwinding panics on Redox](https://github.com/rust-lang/rust/pull/43917)
- [Now runs LLVM in parallel during translation phase.](https://github.com/rust-lang/rust/pull/43506)
  This should reduce peak memory usage.

## Libraries

- [Generate builtin impls for `Clone` for all arrays and tuples that
  are `T: Clone`](https://github.com/rust-lang/rust/pull/43690)
- [`Stdin`, `Stdout`, and `Stderr` now implement `AsRawFd`.](https://github.com/rust-lang/rust/pull/43459)
- [`Rc` and `Arc` now implement `From<&[T]> where T: Clone`, `From<str>`,
  `From<String>`, `From<Box<T>> where T: ?Sized`, and `From<Vec<T>>`.](https://github.com/rust-lang/rust/pull/42565)

## Stabilized APIs

[`std::mem::discriminant`](../../core/mem/discriminant-function.md)

## Cargo

- [You can now call `cargo install` with multiple package names](https://github.com/rust-lang/cargo/pull/4216)
- [Cargo commands inside a virtual workspace will now implicitly
  pass `--all`](https://github.com/rust-lang/cargo/pull/4335)
- [Added a `[patch]` section to `Cargo.toml` to handle
  prepublication dependencies](https://github.com/rust-lang/cargo/pull/4123) [RFC 1969](https://github.com/rust-lang/rfcs/pull/1969)
- [`include` & `exclude` fields in `Cargo.toml` now accept gitignore
  like patterns](https://github.com/rust-lang/cargo/pull/4270)
- [Added the `--all-targets` option](https://github.com/rust-lang/cargo/pull/4400)
- [Using required dependencies as a feature is now deprecated and emits
  a warning](https://github.com/rust-lang/cargo/pull/4364)

## Misc

- [Cargo docs are moving](https://github.com/rust-lang/rust/pull/43916)
  to [doc.rust-lang.org/cargo](../../cargo/the-cargo-book.md)
- [The rustdoc book is now available](https://github.com/rust-lang/rust/pull/43863)
  at [doc.rust-lang.org/rustdoc](../../rustdoc/what-is-rustdoc/first-run-on-a-crate.md)
- [Added a preview of RLS has been made available through rustup](https://github.com/rust-lang/rust/pull/44204)
  Install with `rustup component add rls-preview`
- [`std::os` documentation for Unix, Linux, and Windows now appears on doc.rust-lang.org](https://github.com/rust-lang/rust/pull/43348)
  Previously only showed `std::os::unix`.

## Compatibility Notes

- [Changes in method matching against higher-ranked types](https://github.com/rust-lang/rust/pull/43880) This may cause
  breakage in subtyping corner cases. [A more in-depth explanation is available.](https://github.com/rust-lang/rust/issues/44224#issuecomment-330058902)
- [rustc's JSON error output's byte position start at top of file.](https://github.com/rust-lang/rust/pull/42973)
  Was previously relative to the rustc's internal `CodeMap` struct which
  required the unstable library `libsyntax` to correctly use.
- [`unused_results` lint no longer ignores booleans](https://github.com/rust-lang/rust/pull/43728)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
