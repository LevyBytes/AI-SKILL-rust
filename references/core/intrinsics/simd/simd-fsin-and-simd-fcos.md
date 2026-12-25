# SIMD intrinsics: `simd_fsin` and `simd_fcos`

## `simd_fsin`

```rust
pub unsafe fn simd_fsin<T>(a: T) -> T
```

`std::intrinsics::simd::simd_fsin`, also `core::intrinsics::simd::simd_fsin`. Nightly-only: `core_intrinsics`.

`T` must be a vector of floats.

## `simd_fcos`

```rust
pub unsafe fn simd_fcos<T>(a: T) -> T
```

`std::intrinsics::simd::simd_fcos`, also `core::intrinsics::simd::simd_fcos`. Nightly-only: `core_intrinsics`.

`T` must be a vector of floats.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L805).
