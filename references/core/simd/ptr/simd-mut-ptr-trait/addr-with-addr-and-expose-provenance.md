# `SimdMutPtr`: `addr`, `with_addr` and `expose_provenance`

## `addr`

```rust
fn addr(self) -> Self::Usize
```

Required. Nightly-only: `portable_simd`.

Gets the "address" portion of the pointer.

Equivalent to calling [`pointer::addr`](../../../primitive-types/pointer-type/address-and-alignment/addr.md) on each element.

## `with_addr`

```rust
fn with_addr(self, addr: Self::Usize) -> Self
```

Required. Nightly-only: `portable_simd`.

Creates a new pointer with the given address.

Equivalent to calling [`pointer::with_addr`](../../../primitive-types/pointer-type/address-and-alignment/with-addr-and-map-addr.md) on each element.

## `expose_provenance`

```rust
fn expose_provenance(self) -> Self::Usize
```

Required. Nightly-only: `portable_simd`.

Exposes the "provenance" part of the pointer for future use in
[`super::with_exposed_provenance_mut`](../ptr-module.md#with_exposed_provenance_mut) and returns the "address" portion.

Equivalent to calling [`pointer::expose_provenance`](../../../primitive-types/pointer-type/address-and-alignment/expose-provenance.md) on each element.

See [`super::with_exposed_provenance_mut`](../ptr-module.md#with_exposed_provenance_mut) for the matching constructor.

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/ptr/mut_ptr.rs#L36).
