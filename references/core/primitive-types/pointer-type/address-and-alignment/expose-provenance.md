# `pointer`: `expose_provenance` on `*const T` and `*mut T`

## `expose_provenance` for `*const T`

```rust
pub fn expose_provenance(self) -> usize
```

`impl<T: PointeeSized> *const T`. Stable since 1.84.0.

Exposes the ["provenance"](../../../ptr/provenance.md#provenance) part of the pointer for future use in
[`with_exposed_provenance`](../../../ptr/with-exposed-provenance.md#with_exposed_provenance) and returns the "address" portion.

This is equivalent to `self as usize`, which semantically discards provenance information.
Furthermore, this (like the `as` cast) has the implicit side-effect of marking the
provenance as 'exposed', so on platforms that support it you can later call
[`with_exposed_provenance`](../../../ptr/with-exposed-provenance.md#with_exposed_provenance) to reconstitute the original pointer including its provenance.

Due to its inherent ambiguity, [`with_exposed_provenance`](../../../ptr/with-exposed-provenance.md#with_exposed_provenance) may not be supported by tools
that help you to stay conformant with the Rust memory model. It is recommended to use
[Strict Provenance](../../../ptr/strict-provenance.md#strict-provenance) APIs such as [`with_addr`](with-addr-and-map-addr.md)
wherever possible, in which case [`addr`](addr.md) should be used instead of `expose_provenance`.

On most platforms this will produce a value with the same bytes as the original pointer,
because all the bytes are dedicated to describing the address. Platforms which need to store
additional information in the pointer may not support this operation, since the 'expose'
side-effect which is required for [`with_exposed_provenance`](../../../ptr/with-exposed-provenance.md#with_exposed_provenance) to work is typically not
available.

This is an [Exposed Provenance](../../../ptr/exposed-provenance.md#exposed-provenance) API.

## `expose_provenance` for `*mut T`

```rust
pub fn expose_provenance(self) -> usize
```

`impl<T: PointeeSized> *mut T`. Stable since 1.84.0.

Exposes the ["provenance"](../../../ptr/provenance.md#provenance) part of the pointer for future use in
[`with_exposed_provenance_mut`](../../../ptr/with-exposed-provenance.md#with_exposed_provenance_mut) and returns the "address" portion.

This is equivalent to `self as usize`, which semantically discards provenance information.
Furthermore, this (like the `as` cast) has the implicit side-effect of marking the
provenance as 'exposed', so on platforms that support it you can later call
[`with_exposed_provenance_mut`](../../../ptr/with-exposed-provenance.md#with_exposed_provenance_mut) to reconstitute the original pointer including its provenance.

Due to its inherent ambiguity, [`with_exposed_provenance_mut`](../../../ptr/with-exposed-provenance.md#with_exposed_provenance_mut) may not be supported by tools
that help you to stay conformant with the Rust memory model. It is recommended to use
[Strict Provenance](../../../ptr/strict-provenance.md#strict-provenance) APIs such as [`with_addr`](with-addr-and-map-addr.md)
wherever possible, in which case [`addr`](addr.md) should be used instead of `expose_provenance`.

On most platforms this will produce a value with the same bytes as the original pointer,
because all the bytes are dedicated to describing the address. Platforms which need to store
additional information in the pointer may not support this operation, since the 'expose'
side-effect which is required for [`with_exposed_provenance_mut`](../../../ptr/with-exposed-provenance.md#with_exposed_provenance_mut) to work is typically not
available.

This is an [Exposed Provenance](../../../ptr/exposed-provenance.md#exposed-provenance) API.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L188), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
