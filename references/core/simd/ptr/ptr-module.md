# `std::simd::ptr`: building pointer vectors from addresses

## `simd::ptr` module

Module `std::simd::ptr`, also `core::simd::ptr`. Nightly-only: `portable_simd`.

Traits for vectors of pointers.

## `without_provenance`

```rust
pub fn without_provenance<T, const N: usize>(addr: Simd<usize, N>) -> Simd<*const T, N>
```

`std::simd::ptr::without_provenance`, also `core::simd::ptr::without_provenance`. Nightly-only: `portable_simd`.

Creates pointers with the given addresses and no provenance.

Equivalent to calling [`core::ptr::without_provenance`](../../ptr/without-provenance.md#without_provenance) on each element.

## `without_provenance_mut`

```rust
pub fn without_provenance_mut<T, const N: usize>(addr: Simd<usize, N>) -> Simd<*mut T, N>
```

`std::simd::ptr::without_provenance_mut`, also `core::simd::ptr::without_provenance_mut`. Nightly-only: `portable_simd`.

Creates mutable pointers with the given addresses and no provenance.

Equivalent to calling [`core::ptr::without_provenance_mut`](../../ptr/without-provenance.md#without_provenance_mut) on each element.

## `with_exposed_provenance`

```rust
pub fn with_exposed_provenance<T, const N: usize>(
    addr: Simd<usize, N>,
) -> Simd<*const T, N>
```

`std::simd::ptr::with_exposed_provenance`, also `core::simd::ptr::with_exposed_provenance`. Nightly-only: `portable_simd`.

Converts addresses back to pointers, picking up some previously "exposed" provenance.

Equivalent to calling [`core::ptr::with_exposed_provenance`](../../ptr/with-exposed-provenance.md#with_exposed_provenance) on each element.

## `with_exposed_provenance_mut`

```rust
pub fn with_exposed_provenance_mut<T, const N: usize>(
    addr: Simd<usize, N>,
) -> Simd<*mut T, N>
```

`std::simd::ptr::with_exposed_provenance_mut`, also `core::simd::ptr::with_exposed_provenance_mut`. Nightly-only: `portable_simd`.

Converts addresses back to mutable pointers, picking up some previously "exposed" provenance.

Equivalent to calling [`core::ptr::with_exposed_provenance_mut`](../../ptr/with-exposed-provenance.md#with_exposed_provenance_mut) on each element.

Source: [`ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/ptr.rs).
