# `std::convert` module: which conversion trait to implement

Module `std::convert`, also `core::convert`. Stable since 1.0.0.

Traits for conversions between types.

The traits in this module provide a way to convert from one type to another type.
Each trait serves a different purpose:

- Implement the [`AsRef`](as-ref-trait/as-ref-trait-and-method.md) trait for cheap reference-to-reference conversions
- Implement the [`AsMut`](as-mut-trait.md) trait for cheap mutable-to-mutable conversions
- Implement the [`From`](from-trait/from-trait-and-method.md#from) trait for consuming value-to-value conversions that cannot fail. This
  automatically provides an implementation of [`Into`](into-trait.md#into)
- Implement the [`TryFrom`](try-from-trait.md) trait for consuming value-to-value conversions that can fail. This
  automatically provides an implementation of [`TryInto`](try-into-trait.md)

The traits in this module are often used as trait bounds for generic functions such that
arguments of multiple types are supported. See the documentation of each trait for examples.

As a library author, you should always prefer implementing [`From<T>`](from-trait/from-trait-and-method.md#from) or
[`TryFrom<T>`](try-from-trait.md) rather than [`Into<U>`](into-trait.md#into) or [`TryInto<U>`](try-into-trait.md),
as [`From`](from-trait/from-trait-and-method.md#from) and [`TryFrom`](try-from-trait.md) provide greater flexibility and offer
equivalent [`Into`](into-trait.md#into) or [`TryInto`](try-into-trait.md) implementations for free, thanks to a
blanket implementation in the standard library. In versions of Rust prior to Rust 1.41,
it was sometimes necessary to implement [`Into`](into-trait.md#into) or [`TryInto`](try-into-trait.md) directly when converting to a
type outside the current crate.

## Generic Implementations

- [`AsRef`](as-ref-trait/as-ref-trait-and-method.md) and [`AsMut`](as-mut-trait.md) auto-dereference if the inner type is a reference
  (but not generally for all [dereferenceable types](../ops/deref-trait/deref-trait-and-example.md#deref))
- [`From`](from-trait/from-trait-and-method.md#from)`<U> for T` implies [`Into`](into-trait.md#into)`<T> for U`
- [`TryFrom`](try-from-trait.md)`<U> for T` implies [`TryInto`](try-into-trait.md)`<T> for U`
- [`From`](from-trait/from-trait-and-method.md#from) and [`Into`](into-trait.md#into) are reflexive, which means that all types can
  `into` themselves and `from` themselves

See each trait for usage examples.

Source: [`convert`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/mod.rs).
