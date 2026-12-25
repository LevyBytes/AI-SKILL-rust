# SIMD reductions: `simd_reduce_all` and `simd_reduce_any`

## `simd_reduce_all`

```rust
pub const unsafe fn simd_reduce_all<T>(x: T) -> bool
```

`std::intrinsics::simd::simd_reduce_all`, also `core::intrinsics::simd::simd_reduce_all`. Nightly-only: `core_intrinsics`.

Checks if all mask values are true.

`T` must be a vector of integers.

### Safety

`x` must contain only `0` or `!0`.

## `simd_reduce_any`

```rust
pub const unsafe fn simd_reduce_any<T>(x: T) -> bool
```

`std::intrinsics::simd::simd_reduce_any`, also `core::intrinsics::simd::simd_reduce_any`. Nightly-only: `core_intrinsics`.

Checks if any mask value is true.

`T` must be a vector of integers.

### Safety

`x` must contain only `0` or `!0`.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L535).
