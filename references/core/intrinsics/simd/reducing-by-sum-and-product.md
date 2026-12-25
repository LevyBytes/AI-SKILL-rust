# SIMD reductions: `simd_reduce_add_ordered`, `simd_reduce_add_unordered`, `simd_reduce_mul_ordered` and `simd_reduce_mul_unordered`

## `simd_reduce_add_ordered`

```rust
pub const unsafe fn simd_reduce_add_ordered<T, U>(x: T, y: U) -> U
```

`std::intrinsics::simd::simd_reduce_add_ordered`, also `core::intrinsics::simd::simd_reduce_add_ordered`. Nightly-only: `core_intrinsics`.

Adds elements within a vector from left to right.

`T` must be a vector of integers or floats.

`U` must be the element type of `T`.

Starting with the value `y`, add the elements of `x` and accumulate.

## `simd_reduce_add_unordered`

```rust
pub unsafe fn simd_reduce_add_unordered<T, U>(x: T) -> U
```

`std::intrinsics::simd::simd_reduce_add_unordered`, also `core::intrinsics::simd::simd_reduce_add_unordered`. Nightly-only: `core_intrinsics`.

Adds elements within a vector in arbitrary order. May also be re-associated with
unordered additions on the inputs/outputs.

`T` must be a vector of integers or floats.

`U` must be the element type of `T`.

## `simd_reduce_mul_ordered`

```rust
pub const unsafe fn simd_reduce_mul_ordered<T, U>(x: T, y: U) -> U
```

`std::intrinsics::simd::simd_reduce_mul_ordered`, also `core::intrinsics::simd::simd_reduce_mul_ordered`. Nightly-only: `core_intrinsics`.

Multiplies elements within a vector from left to right.

`T` must be a vector of integers or floats.

`U` must be the element type of `T`.

Starting with the value `y`, multiply the elements of `x` and accumulate.

## `simd_reduce_mul_unordered`

```rust
pub unsafe fn simd_reduce_mul_unordered<T, U>(x: T) -> U
```

`std::intrinsics::simd::simd_reduce_mul_unordered`, also `core::intrinsics::simd::simd_reduce_mul_unordered`. Nightly-only: `core_intrinsics`.

Multiplies elements within a vector in arbitrary order. May also be re-associated with
unordered additions on the inputs/outputs.

`T` must be a vector of integers or floats.

`U` must be the element type of `T`.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L494).
