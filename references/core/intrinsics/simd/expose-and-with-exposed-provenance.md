# SIMD intrinsics: `simd_expose_provenance` and `simd_with_exposed_provenance`

## `simd_expose_provenance`

```rust
pub unsafe fn simd_expose_provenance<T, U>(ptr: T) -> U
```

`std::intrinsics::simd::simd_expose_provenance`, also `core::intrinsics::simd::simd_expose_provenance`. Nightly-only: `core_intrinsics`.

Exposes a vector of pointers as a vector of addresses.

`T` must be a vector of pointers.

`U` must be a vector of `usize` with the same length as `T`.

## `simd_with_exposed_provenance`

```rust
pub const unsafe fn simd_with_exposed_provenance<T, U>(addr: T) -> U
```

`std::intrinsics::simd::simd_with_exposed_provenance`, also `core::intrinsics::simd::simd_with_exposed_provenance`. Nightly-only: `core_intrinsics`.

Creates a vector of pointers from a vector of addresses.

`T` must be a vector of `usize`.

`U` must be a vector of pointers, with the same length as `T`.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L687).
