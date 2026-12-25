# `std::intrinsics::simd::simd_fabs`: absolute value per lane

```rust
pub const unsafe fn simd_fabs<T>(x: T) -> T
```

`std::intrinsics::simd::simd_fabs`, also `core::intrinsics::simd::simd_fabs`. Nightly-only: `core_intrinsics`.

Returns absolute value of a vector, elementwise.

`T` must be a vector of floating-point primitive types.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L251).
