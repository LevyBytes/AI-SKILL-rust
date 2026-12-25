# Rust 1.22.0 (2017-11-22)

## Language

- [`non_snake_case` lint now allows extern no-mangle functions](https://github.com/rust-lang/rust/pull/44966)
- [Now accepts underscores in unicode escapes](https://github.com/rust-lang/rust/pull/43716)
- [`T op= &T` now works for numeric types.](https://github.com/rust-lang/rust/pull/44287) eg. `let mut x = 2; x += &8;`
- [types that impl `Drop` are now allowed in `const` and `static` types](https://github.com/rust-lang/rust/pull/44456)

## Compiler

- [rustc now defaults to having 16 codegen units at debug on supported platforms.](https://github.com/rust-lang/rust/pull/45064)
- [rustc will no longer inline in codegen units when compiling for debug](https://github.com/rust-lang/rust/pull/45075)
  This should decrease compile times for debug builds.
- [strict memory alignment now enabled on ARMv6](https://github.com/rust-lang/rust/pull/45094)
- [Remove support for the PNaCl target `le32-unknown-nacl`](https://github.com/rust-lang/rust/pull/45041)

## Libraries

- [Allow atomic operations up to 32 bits
  on `armv5te_unknown_linux_gnueabi`](https://github.com/rust-lang/rust/pull/44978)
- [`Box<Error>` now impls `From<Cow<str>>`](https://github.com/rust-lang/rust/pull/44466)
- [`std::mem::Discriminant` is now guaranteed to be `Send + Sync`](https://github.com/rust-lang/rust/pull/45095)
- [`fs::copy` now returns the length of the main stream on NTFS.](https://github.com/rust-lang/rust/pull/44895)
- [Properly detect overflow in `Instant += Duration`.](https://github.com/rust-lang/rust/pull/44220)
- [impl `Hasher` for `{&mut Hasher, Box<Hasher>}`](https://github.com/rust-lang/rust/pull/44015)
- [impl `fmt::Debug` for `SplitWhitespace`.](https://github.com/rust-lang/rust/pull/44303)
- [`Option<T>` now impls `Try`](https://github.com/rust-lang/rust/pull/42526) This allows for using `?` with `Option` types.

## Cargo

- [Cargo will now build multi file examples in subdirectories of the `examples`
  folder that have a `main.rs` file.](https://github.com/rust-lang/cargo/pull/4496)
- [Changed `[root]` to `[package]` in `Cargo.lock`](https://github.com/rust-lang/cargo/pull/4571) Packages with
  the old format will continue to work and can be updated with `cargo update`.
- [Now supports vendoring git repositories](https://github.com/rust-lang/cargo/pull/3992)

## Misc

- [`libbacktrace` is now available on Apple platforms.](https://github.com/rust-lang/rust/pull/44251)
- [Stabilised the `compile_fail` attribute for code fences in doc-comments.](https://github.com/rust-lang/rust/pull/43949)
  This now lets you specify that a given code example will fail to compile.

## Compatibility Notes

- [The minimum Android version that rustc can build for has been bumped
  to `4.0` from `2.3`](https://github.com/rust-lang/rust/pull/45656)
- [Allowing `T op= &T` for numeric types has broken some type
  inference cases](https://github.com/rust-lang/rust/issues/45480)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
