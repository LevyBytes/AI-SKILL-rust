# `NonNull`: `addr`, `with_addr`, `map_addr` and `without_provenance`

## `without_provenance`

```rust
#[must_use]
pub const fn without_provenance(addr: NonZero<usize>) -> Self
```

`impl<T: Sized> NonNull<T>`. Stable since 1.89.0; const since 1.89.0.

Creates a pointer with the given address and no [provenance](../provenance.md#provenance).

For more details, see the equivalent method on a raw pointer, [`ptr::without_provenance_mut`](../without-provenance.md#without_provenance_mut).

This is a [Strict Provenance](../strict-provenance.md#strict-provenance) API.

## `addr`

```rust
#[must_use]
pub fn addr(self) -> NonZero<usize>
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.84.0.

Gets the "address" portion of the pointer.

For more details, see the equivalent method on a raw pointer, [`pointer::addr`](../../primitive-types/pointer-type/address-and-alignment/addr.md).

This is a [Strict Provenance](../strict-provenance.md#strict-provenance) API.

## `with_addr`

```rust
#[must_use]
pub fn with_addr(self, addr: NonZero<usize>) -> Self
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.84.0.

Creates a new pointer with the given address and the [provenance](../provenance.md#provenance) of
`self`.

For more details, see the equivalent method on a raw pointer, [`pointer::with_addr`](../../primitive-types/pointer-type/address-and-alignment/with-addr-and-map-addr.md).

This is a [Strict Provenance](../strict-provenance.md#strict-provenance) API.

## `map_addr`

```rust
#[must_use]
pub fn map_addr(self, f: impl FnOnce(NonZero<usize>) -> NonZero<usize>) -> Self
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.84.0.

Creates a new pointer by mapping `self`'s address to a new one, preserving the
[provenance](../provenance.md#provenance) of `self`.

For more details, see the equivalent method on a raw pointer, [`pointer::map_addr`](../../primitive-types/pointer-type/address-and-alignment/with-addr-and-map-addr.md).

This is a [Strict Provenance](../strict-provenance.md#strict-provenance) API.

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L103).
