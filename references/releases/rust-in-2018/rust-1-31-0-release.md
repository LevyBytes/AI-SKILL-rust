# Rust 1.31.0 (2018-12-06)

## Language

- 🎉 [This version marks the release of the 2018 edition of Rust.](https://github.com/rust-lang/rust/pull/54057/) 🎉
- [New lifetime elision rules now allow for eliding lifetimes in functions and
  impl headers.](https://github.com/rust-lang/rust/pull/54778/) E.g. `impl<'a> Reader for BufReader<'a> {}` can now be
  `impl Reader for BufReader<'_> {}`. Lifetimes are still required to be defined
  in structs.
- [You can now define and use `const` functions.](https://github.com/rust-lang/rust/pull/54835/) These are currently
  a strict minimal subset of the [const fn RFC](https://github.com/rust-lang/rfcs/pull/911). Refer to the
  [language reference](../../language/items/functions/functions.md#const-functions) for what exactly is available.
- [You can now use tool lints, which allow you to scope lints from external
  tools using attributes.](https://github.com/rust-lang/rust/pull/54870/) E.g. `#[allow(clippy::filter_map)]`.
- [`#[no_mangle]` and `#[export_name]` attributes can now be located anywhere in
  a crate, not just in exported functions.](https://github.com/rust-lang/rust/pull/54451/)
- [You can now use parentheses in pattern matches.](https://github.com/rust-lang/rust/pull/54497/)

## Compiler

- [Updated musl to 1.1.20](https://github.com/rust-lang/rust/pull/54430/)

## Libraries

- [You can now convert `num::NonZero*` types to their raw equivalents using the
  `From` trait.](https://github.com/rust-lang/rust/pull/54240/) E.g. `u8` now implements `From<NonZeroU8>`.
- [You can now convert a `&Option<T>` into `Option<&T>` and `&mut Option<T>`
  into `Option<&mut T>` using the `From` trait.](https://github.com/rust-lang/rust/pull/53218/)
- [You can now multiply (`*`) a `time::Duration` by a `u32`.](https://github.com/rust-lang/rust/pull/52813/)

## Stabilized APIs

- [`slice::align_to`](../../core/primitive-types/slice-type/views-and-pointers/align-to-and-align-to-mut.md#align_to)
- [`slice::align_to_mut`](../../core/primitive-types/slice-type/views-and-pointers/align-to-and-align-to-mut.md#align_to_mut)
- [`slice::chunks_exact`](../../core/primitive-types/slice-type/chunks-and-windows/chunks-exact-and-chunks-exact-mut.md#chunks_exact)
- [`slice::chunks_exact_mut`](../../core/primitive-types/slice-type/chunks-and-windows/chunks-exact-and-chunks-exact-mut.md#chunks_exact_mut)
- [`slice::rchunks`](../../core/primitive-types/slice-type/chunks-and-windows/rchunks-and-rchunks-mut.md#rchunks)
- [`slice::rchunks_mut`](../../core/primitive-types/slice-type/chunks-and-windows/rchunks-and-rchunks-mut.md#rchunks_mut)
- [`slice::rchunks_exact`](../../core/primitive-types/slice-type/chunks-and-windows/rchunks-exact-and-rchunks-exact-mut.md#rchunks_exact)
- [`slice::rchunks_exact_mut`](../../core/primitive-types/slice-type/chunks-and-windows/rchunks-and-rchunks-mut.md#rchunks_mut)
- [`Option::replace`](../../core/option/option-enum/replace.md)

## Cargo

- [Cargo will now download crates in parallel using HTTP/2.](https://github.com/rust-lang/cargo/pull/6005/)
- [You can now rename packages in your Cargo.toml](https://github.com/rust-lang/cargo/pull/6319/) We have a guide
  on [how to use the `package` key in your dependencies.](../../cargo/cargo-reference/specifying-dependencies/renaming-dependencies.md)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
