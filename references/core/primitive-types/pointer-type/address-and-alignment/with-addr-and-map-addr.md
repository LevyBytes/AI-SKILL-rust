# `pointer`: `with_addr` and `map_addr`

## `with_addr` for `*const T`

```rust
#[must_use]
pub fn with_addr(self, addr: usize) -> Self
```

`impl<T: PointeeSized> *const T`. Stable since 1.84.0.

Creates a new pointer with the given address and the [provenance](../../../ptr/provenance.md#provenance) of
`self`.

This is similar to a `addr as *const T` cast, but copies
the *provenance* of `self` to the new pointer.
This avoids the inherent ambiguity of the unary cast.

This is equivalent to using [`wrapping_offset`](../arithmetic/wrapping-offset-and-wrapping-byte-offset-on-const.md#wrapping_offset) to offset
`self` to the given address, and therefore has all the same capabilities and restrictions.

This is a [Strict Provenance](../../../ptr/strict-provenance.md#strict-provenance) API.

## `with_addr` for `*mut T`

```rust
#[must_use]
pub fn with_addr(self, addr: usize) -> Self
```

`impl<T: PointeeSized> *mut T`. Stable since 1.84.0.

Creates a new pointer with the given address and the [provenance](../../../ptr/provenance.md#provenance) of
`self`.

This is similar to a `addr as *mut T` cast, but copies
the *provenance* of `self` to the new pointer.
This avoids the inherent ambiguity of the unary cast.

This is equivalent to using [`wrapping_offset`](../arithmetic/wrapping-offset-and-wrapping-byte-offset-on-const.md#wrapping_offset) to offset
`self` to the given address, and therefore has all the same capabilities and restrictions.

This is a [Strict Provenance](../../../ptr/strict-provenance.md#strict-provenance) API.

## `map_addr` for `*const T`

```rust
#[must_use]
pub fn map_addr(self, f: impl FnOnce(usize) -> usize) -> Self
```

`impl<T: PointeeSized> *const T`. Stable since 1.84.0.

Creates a new pointer by mapping `self`'s address to a new one, preserving the
[provenance](../../../ptr/provenance.md#provenance) of `self`.

This is a convenience for `with_addr`, see that method for details.

This is a [Strict Provenance](../../../ptr/strict-provenance.md#strict-provenance) API.

## `map_addr` for `*mut T`

```rust
#[must_use]
pub fn map_addr(self, f: impl FnOnce(usize) -> usize) -> Self
```

`impl<T: PointeeSized> *mut T`. Stable since 1.84.0.

Creates a new pointer by mapping `self`'s address to a new one, preserving the original
pointer's [provenance](../../../ptr/provenance.md#provenance).

This is a convenience for `with_addr`, see that method for details.

This is a [Strict Provenance](../../../ptr/strict-provenance.md#strict-provenance) API.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L206), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
