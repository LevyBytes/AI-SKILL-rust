# `NonNull`: `expose_provenance` and `with_exposed_provenance`

## `with_exposed_provenance`

```rust
pub fn with_exposed_provenance(addr: NonZero<usize>) -> Self
```

`impl<T: Sized> NonNull<T>`. Stable since 1.89.0; const is nightly-only: `const_nonnull_with_exposed_provenance`.

Converts an address back to a mutable pointer, picking up some previously 'exposed'
[provenance](../provenance.md#provenance).

For more details, see the equivalent method on a raw pointer, [`ptr::with_exposed_provenance_mut`](../with-exposed-provenance.md#with_exposed_provenance_mut).

This is an [Exposed Provenance](../exposed-provenance.md#exposed-provenance) API.

## `expose_provenance`

```rust
pub fn expose_provenance(self) -> NonZero<usize>
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.89.0.

Exposes the ["provenance"](../provenance.md#provenance) part of the pointer for future use in
[`with_exposed_provenance`](#with_exposed_provenance) and returns the "address" portion.

For more details, see the equivalent method on a raw pointer, [`pointer::expose_provenance`](../../primitive-types/pointer-type/address-and-alignment/expose-provenance.md).

This is an [Exposed Provenance](../exposed-provenance.md#exposed-provenance) API.

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L145).
