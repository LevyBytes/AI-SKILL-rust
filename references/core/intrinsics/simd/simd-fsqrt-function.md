# `std::intrinsics::simd::simd_fsqrt`: square root per lane

```rust
pub unsafe fn simd_fsqrt<T>(x: T) -> T
```

`std::intrinsics::simd::simd_fsqrt`, also `core::intrinsics::simd::simd_fsqrt`. Nightly-only: `core_intrinsics`.

Takes the square root of each element.

`T` must be a vector of floats.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L776).
