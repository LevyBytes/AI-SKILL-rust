# SIMD intrinsics: `simd_flog`, `simd_flog2` and `simd_flog10`

## `simd_flog`

```rust
pub unsafe fn simd_flog<T>(a: T) -> T
```

`std::intrinsics::simd::simd_flog`, also `core::intrinsics::simd::simd_flog`. Nightly-only: `core_intrinsics`.

`T` must be a vector of floats.

## `simd_flog2`

```rust
pub unsafe fn simd_flog2<T>(a: T) -> T
```

`std::intrinsics::simd::simd_flog2`, also `core::intrinsics::simd::simd_flog2`. Nightly-only: `core_intrinsics`.

`T` must be a vector of floats.

## `simd_flog10`

```rust
pub unsafe fn simd_flog10<T>(a: T) -> T
```

`std::intrinsics::simd::simd_flog10`, also `core::intrinsics::simd::simd_flog10`. Nightly-only: `core_intrinsics`.

`T` must be a vector of floats.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L847).
