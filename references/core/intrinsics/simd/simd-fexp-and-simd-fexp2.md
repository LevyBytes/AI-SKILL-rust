# SIMD intrinsics: `simd_fexp` and `simd_fexp2`

## `simd_fexp`

```rust
pub unsafe fn simd_fexp<T>(a: T) -> T
```

`std::intrinsics::simd::simd_fexp`, also `core::intrinsics::simd::simd_fexp`. Nightly-only: `core_intrinsics`.

`T` must be a vector of floats.

## `simd_fexp2`

```rust
pub unsafe fn simd_fexp2<T>(a: T) -> T
```

`std::intrinsics::simd::simd_fexp2`, also `core::intrinsics::simd::simd_fexp2`. Nightly-only: `core_intrinsics`.

`T` must be a vector of floats.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L819).
