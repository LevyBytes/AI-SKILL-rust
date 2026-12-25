# `std::intrinsics::simd::simd_arith_offset`: wrapping pointer arithmetic per lane

```rust
pub const unsafe fn simd_arith_offset<T, U>(ptr: T, offset: U) -> T
```

`std::intrinsics::simd::simd_arith_offset`, also `core::intrinsics::simd::simd_arith_offset`. Nightly-only: `core_intrinsics`.

Calculates the offset from a pointer vector elementwise, potentially
wrapping.

`T` must be a vector of pointers.

`U` must be a vector of `isize` or `usize` with the same number of elements as `T`.

Operates as if by `<ptr>::wrapping_offset`.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L671).
