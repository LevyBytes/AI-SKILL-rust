# SIMD reductions: `simd_reduce_max` and `simd_reduce_min`

## `simd_reduce_max`

```rust
pub const unsafe fn simd_reduce_max<T, U>(x: T) -> U
```

`std::intrinsics::simd::simd_reduce_max`, also `core::intrinsics::simd::simd_reduce_max`. Nightly-only: `core_intrinsics`.

Returns the maximum element of a vector.

`T` must be a vector of integers.

`U` must be the element type of `T`.

## `simd_reduce_min`

```rust
pub const unsafe fn simd_reduce_min<T, U>(x: T) -> U
```

`std::intrinsics::simd::simd_reduce_min`, also `core::intrinsics::simd::simd_reduce_min`. Nightly-only: `core_intrinsics`.

Returns the minimum element of a vector.

`T` must be a vector of integers.

`U` must be the element type of `T`.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L554).
