# `std::intrinsics::simd::simd_splat`: one value in every lane

```rust
pub const unsafe fn simd_splat<T, U>(value: U) -> T
```

`std::intrinsics::simd::simd_splat`, also `core::intrinsics::simd::simd_splat`. Nightly-only: `core_intrinsics`.

Creates a vector where every lane has the provided value.

`T` must be a vector with element type `U`.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L62).
