# Rust 1.55.0 (2021-09-09)

## Language

- [You can now write open "from" range patterns (`X..`), which will start at `X` and
  will end at the maximum value of the integer.](https://github.com/rust-lang/rust/pull/83918)
- [You can now explicitly import the prelude of different editions
  through `std::prelude` (e.g. `use std::prelude::rust_2021::*;`).](https://github.com/rust-lang/rust/pull/86294)

## Compiler

- [Added tier 3\* support for `powerpc64le-unknown-freebsd`.](https://github.com/rust-lang/rust/pull/83572)

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
   information on Rust's tiered platform support.

## Libraries

- [Updated std's float parsing to use the Eisel-Lemire algorithm.](https://github.com/rust-lang/rust/pull/86761)
  These improvements should in general provide faster string parsing of floats,
  no longer reject certain valid floating point values, and reduce
  the produced code size for non-stripped artifacts.
- [`string::Drain` now implements `AsRef<str>` and `AsRef<[u8]>`.](https://github.com/rust-lang/rust/pull/86858)

## Stabilised APIs

- [`Bound::cloned`](../../core/ops/ranges/bound-enum/copied-and-cloned.md#cloned)
- [`Drain::as_str`](../../alloc/string/drain-struct.md#as_str)
- [`IntoInnerError::into_error`](../../alloc/io/into-inner-error-struct/error-and-into-error.md#into_error)
- [`IntoInnerError::into_parts`](../../alloc/io/into-inner-error-struct/into-inner-and-into-parts.md#into_parts)
- [`MaybeUninit::assume_init_mut`](../../core/mem/maybe-uninit-union/assume-init-ref-and-assume-init-mut.md)
- [`MaybeUninit::assume_init_ref`](../../core/mem/maybe-uninit-union/assume-init-ref-and-assume-init-mut.md#assume_init_ref)
- [`MaybeUninit::write`](../../core/mem/maybe-uninit-union/write.md)
- [`array::map`](../../core/primitive-types/array-type/map.md)
- [`ops::ControlFlow`](../../core/ops/early-return/control-flow-enum/control-flow-enum.md)
- [`x86::_bittest`](../../core/arch/x86/bittest-and-set-reset-or-complement.md)
- [`x86::_bittestandcomplement`](../../core/arch/x86/bittest-and-set-reset-or-complement.md)
- [`x86::_bittestandreset`](../../core/arch/x86/bittest-and-set-reset-or-complement.md)
- [`x86::_bittestandset`](../../core/arch/x86/bittest-and-set-reset-or-complement.md)
- [`x86_64::_bittest64`](../../core/arch/x86-64/bittest64-and-set-reset-or-complement.md)
- [`x86_64::_bittestandcomplement64`](../../core/arch/x86-64/bittest64-and-set-reset-or-complement.md)
- [`x86_64::_bittestandreset64`](../../core/arch/x86-64/bittest64-and-set-reset-or-complement.md)
- [`x86_64::_bittestandset64`](../../core/arch/x86-64/bittest64-and-set-reset-or-complement.md)

The following previously stable functions are now `const`.

- [`str::from_utf8_unchecked`](../../core/str/from-utf8-unchecked-and-unchecked-mut-functions.md)

## Cargo

- [Cargo will now deduplicate compiler diagnostics to the terminal when invoking
  rustc in parallel such as when using `cargo test`.](https://github.com/rust-lang/cargo/pull/9675)
- [The package definition in `cargo metadata` now includes the `"default_run"`
  field from the manifest.](https://github.com/rust-lang/cargo/pull/9550)
- [Added `cargo d` as an alias for `cargo doc`.](https://github.com/rust-lang/cargo/pull/9680)
- [Added `{lib}` as formatting option for `cargo tree` to print the `"lib_name"`
  of packages.](https://github.com/rust-lang/cargo/pull/9663)

## Rustdoc

- [Added "Go to item on exact match" search option.](https://github.com/rust-lang/rust/pull/85876)
- [The "Implementors" section on traits no longer shows redundant
  method definitions.](https://github.com/rust-lang/rust/pull/85970)
- [Trait implementations are toggled open by default.](https://github.com/rust-lang/rust/pull/86260) This should make the
  implementations more searchable by tools like `CTRL+F` in your browser.
- [Intra-doc links should now correctly resolve associated items (e.g. methods)
  through type aliases.](https://github.com/rust-lang/rust/pull/86334)
- [Traits which are marked with `#[doc(hidden)]` will no longer appear in the
  "Trait Implementations" section.](https://github.com/rust-lang/rust/pull/86513)

## Compatibility Notes

- [std functions that return an `io::Error` will no longer use the
  `ErrorKind::Other` variant.](https://github.com/rust-lang/rust/pull/85746) This is to better reflect that these
  kinds of errors could be categorised [into newer more specific `ErrorKind`
  variants](https://github.com/rust-lang/rust/pull/79965), and that they do not represent a user error.
- [Using environment variable names with `process::Command` on Windows now
  behaves as expected.](https://github.com/rust-lang/rust/pull/85270) Previously using environment variables with
  `Command` would cause them to be ASCII-uppercased.
- [Rustdoc will now warn on using rustdoc lints that aren't prefixed
  with `rustdoc::`](https://github.com/rust-lang/rust/pull/86849)
- `RUSTFLAGS` is no longer set for build scripts. Build scripts
  should use `CARGO_ENCODED_RUSTFLAGS` instead. See the
  [documentation](../../cargo/cargo-reference/environment-variables/how-to-read-build-script-variables.md)
  for more details.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
