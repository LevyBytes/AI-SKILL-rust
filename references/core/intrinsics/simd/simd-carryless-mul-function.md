# `std::intrinsics::simd::simd_carryless_mul`: polynomial product per lane

```rust
pub unsafe fn simd_carryless_mul<T>(a: T, b: T) -> T
```

`std::intrinsics::simd::simd_carryless_mul`, also `core::intrinsics::simd::simd_carryless_mul`. Nightly-only: `core_intrinsics`.

Compute the carry-less product.

This is similar to long multiplication except that the carry is discarded.

This operation can be used to model multiplication in `GF(2)[X]`, the polynomial
ring over `GF(2)`.

`T` must be a vector of integers.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L180).
