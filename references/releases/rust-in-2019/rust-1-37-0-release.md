# Rust 1.37.0 (2019-08-15)

## Language

- `#[must_use]` will now warn if the type is contained in a [tuple](https://github.com/rust-lang/rust/pull/61100/),
  [`Box`](https://github.com/rust-lang/rust/pull/62228/), or an [array](https://github.com/rust-lang/rust/pull/62235/) and unused.
- [You can now use the `cfg` and `cfg_attr` attributes on
  generic parameters.](https://github.com/rust-lang/rust/pull/61547/)
- [You can now use enum variants through type alias.](https://github.com/rust-lang/rust/pull/61682/) e.g. You can
  write the following:
  ```rust
  type MyOption = Option<u8>;

  fn increment_or_zero(x: MyOption) -> u8 {
      match x {
          MyOption::Some(y) => y + 1,
          MyOption::None => 0,
      }
  }
  ```
- [You can now use `_` as an identifier for consts.](https://github.com/rust-lang/rust/pull/61347/) e.g. You can write
  `const _: u32 = 5;`.
- [You can now use `#[repr(align(X)]` on enums.](https://github.com/rust-lang/rust/pull/61229/)
- [The  `?` Kleene macro operator is now available in the
  2015 edition.](https://github.com/rust-lang/rust/pull/60932/)

## Compiler

- [You can now enable Profile-Guided Optimization with the `-C profile-generate`
  and `-C profile-use` flags.](https://github.com/rust-lang/rust/pull/61268/) For more information on how to use profile
  guided optimization, please refer to the [rustc book](../../compiler/profile-guided-optimization/what-it-does-and-which-method-to-choose.md).
- [The `rust-lldb` wrapper script should now work again.](https://github.com/rust-lang/rust/pull/61827/)

## Libraries

- [`mem::MaybeUninit<T>` is now ABI-compatible with `T`.](https://github.com/rust-lang/rust/pull/61802/)

## Stabilized APIs

- [`BufReader::buffer`](../../alloc/io/buf-reader-struct/buffer-and-capacity.md#buffer)
- [`BufWriter::buffer`](../../alloc/io/buf-writer-struct/buffer-and-capacity.md#buffer)
- [`Cell::from_mut`](../../core/cell/cell-struct/from-mut.md)
- [`Cell<[T]>::as_slice_of_cells`](../../core/cell/cell-struct/as-slice-of-cells-and-as-array-of-cells.md#as_slice_of_cells)
- [`DoubleEndedIterator::nth_back`](../../core/iter/double-ended-iterator-trait/nth-back.md)
- [`Option::xor`](../../core/option/option-enum/xor.md)
- [`Wrapping::reverse_bits`](../../core/num/wrapping-struct/integer-methods/reverse-bits.md)
- [`i128::reverse_bits`](../../core/primitive-types/integer-types/bit-operations/reverse-bits.md)
- [`i16::reverse_bits`](../../core/primitive-types/integer-types/bit-operations/reverse-bits.md)
- [`i32::reverse_bits`](../../core/primitive-types/integer-types/bit-operations/reverse-bits.md)
- [`i64::reverse_bits`](../../core/primitive-types/integer-types/bit-operations/reverse-bits.md)
- [`i8::reverse_bits`](../../core/primitive-types/integer-types/bit-operations/reverse-bits.md)
- [`isize::reverse_bits`](../../core/primitive-types/integer-types/bit-operations/reverse-bits.md)
- [`slice::copy_within`](../../core/primitive-types/slice-type/filling-and-copying/copy-within.md)
- [`u128::reverse_bits`](../../core/primitive-types/integer-types/bit-operations/reverse-bits.md)
- [`u16::reverse_bits`](../../core/primitive-types/integer-types/bit-operations/reverse-bits.md)
- [`u32::reverse_bits`](../../core/primitive-types/integer-types/bit-operations/reverse-bits.md)
- [`u64::reverse_bits`](../../core/primitive-types/integer-types/bit-operations/reverse-bits.md)
- [`u8::reverse_bits`](../../core/primitive-types/integer-types/bit-operations/reverse-bits.md)
- [`usize::reverse_bits`](../../core/primitive-types/integer-types/bit-operations/reverse-bits.md)

## Cargo

- [`Cargo.lock` files are now included by default when publishing executable crates
  with executables.](https://github.com/rust-lang/cargo/pull/7026/)
- [You can now specify `default-run="foo"` in `[package]` to specify the
  default executable to use for `cargo run`.](https://github.com/rust-lang/cargo/pull/7056/)

## Compatibility Notes

- [Using `...` for inclusive range patterns will now warn by default.](https://github.com/rust-lang/rust/pull/61342/)
  Please transition your code to using the `..=` syntax for inclusive
  ranges instead.
- [Using a trait object without the `dyn` will now warn by default.](https://github.com/rust-lang/rust/pull/61203/)
  Please transition your code to use `dyn Trait` for trait objects instead.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
