# `pointer`: `addr` on `*const T` and `*mut T`

## `addr` for `*const T`

```rust
#[must_use]
pub fn addr(self) -> usize
```

`impl<T: PointeeSized> *const T`. Stable since 1.84.0.

Gets the "address" portion of the pointer.

This is similar to `self as usize`, except that the [provenance](../../../ptr/provenance.md#provenance) of
the pointer is discarded and not [exposed](../../../ptr/exposed-provenance.md#exposed-provenance). This means that
casting the returned address back to a pointer yields a [pointer without
provenance](../../../ptr/without-provenance.md#without_provenance), which is undefined behavior to dereference. To properly
restore the lost information and obtain a dereferenceable pointer, use
[`with_addr`](with-addr-and-map-addr.md) or [`map_addr`](with-addr-and-map-addr.md).

If using those APIs is not possible because there is no way to preserve a pointer with the
required provenance, then Strict Provenance might not be for you. Use pointer-integer casts
or [`expose_provenance`](expose-provenance.md) and [`with_exposed_provenance`](../../../ptr/with-exposed-provenance.md#with_exposed_provenance)
instead. However, note that this makes your code less portable and less amenable to tools
that check for compliance with the Rust memory model.

On most platforms this will produce a value with the same bytes as the original
pointer, because all the bytes are dedicated to describing the address.
Platforms which need to store additional information in the pointer may
perform a change of representation to produce a value containing only the address
portion of the pointer. What that means is up to the platform to define.

This is a [Strict Provenance](../../../ptr/strict-provenance.md#strict-provenance) API.

## `addr` for `*mut T`

```rust
#[must_use]
pub fn addr(self) -> usize
```

`impl<T: PointeeSized> *mut T`. Stable since 1.84.0.

Gets the "address" portion of the pointer.

This is similar to `self as usize`, except that the [provenance](../../../ptr/provenance.md#provenance) of
the pointer is discarded and not [exposed](../../../ptr/exposed-provenance.md#exposed-provenance). This means that
casting the returned address back to a pointer yields a [pointer without
provenance](../../../ptr/without-provenance.md#without_provenance_mut), which is undefined behavior to dereference. To properly
restore the lost information and obtain a dereferenceable pointer, use
[`with_addr`](with-addr-and-map-addr.md) or [`map_addr`](with-addr-and-map-addr.md).

If using those APIs is not possible because there is no way to preserve a pointer with the
required provenance, then Strict Provenance might not be for you. Use pointer-integer casts
or [`expose_provenance`](expose-provenance.md) and [`with_exposed_provenance`](../../../ptr/with-exposed-provenance.md#with_exposed_provenance)
instead. However, note that this makes your code less portable and less amenable to tools
that check for compliance with the Rust memory model.

On most platforms this will produce a value with the same bytes as the original
pointer, because all the bytes are dedicated to describing the address.
Platforms which need to store additional information in the pointer may
perform a change of representation to produce a value containing only the address
portion of the pointer. What that means is up to the platform to define.

This is a [Strict Provenance](../../../ptr/strict-provenance.md#strict-provenance) API.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L154), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
