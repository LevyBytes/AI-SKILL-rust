# SIMD reductions: `simd_reduce_and`, `simd_reduce_or` and `simd_reduce_xor`

## `simd_reduce_and`

```rust
pub const unsafe fn simd_reduce_and<T, U>(x: T) -> U
```

`std::intrinsics::simd::simd_reduce_and`, also `core::intrinsics::simd::simd_reduce_and`. Nightly-only: `core_intrinsics`.

Logical "and"s all elements together.

`T` must be a vector of integers.

`U` must be the element type of `T`.

## `simd_reduce_or`

```rust
pub const unsafe fn simd_reduce_or<T, U>(x: T) -> U
```

`std::intrinsics::simd::simd_reduce_or`, also `core::intrinsics::simd::simd_reduce_or`. Nightly-only: `core_intrinsics`.

Logical "ors" all elements together.

`T` must be a vector of integers.

`U` must be the element type of `T`.

## `simd_reduce_xor`

```rust
pub const unsafe fn simd_reduce_xor<T, U>(x: T) -> U
```

`std::intrinsics::simd::simd_reduce_xor`, also `core::intrinsics::simd::simd_reduce_xor`. Nightly-only: `core_intrinsics`.

Logical "exclusive ors" all elements together.

`T` must be a vector of integers.

`U` must be the element type of `T`.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L572).
