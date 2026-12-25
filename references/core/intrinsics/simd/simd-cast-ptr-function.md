# `std::intrinsics::simd::simd_cast_ptr`: changing pointee types per lane

```rust
pub const unsafe fn simd_cast_ptr<T, U>(ptr: T) -> U
```

`std::intrinsics::simd::simd_cast_ptr`, also `core::intrinsics::simd::simd_cast_ptr`. Nightly-only: `core_intrinsics`.

Casts a vector of pointers.

`T` and `U` must be vectors of pointers with the same number of elements.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L678).
