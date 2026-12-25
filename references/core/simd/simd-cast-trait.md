# `core::simd::SimdCast`: elements that `cast` can convert

```rust
pub unsafe trait SimdCast: SimdElement
```

`std::simd::SimdCast`, also `core::simd::SimdCast`. Nightly-only: `portable_simd`.

Supporting trait for `Simd::cast`.  Typically doesn't need to be used directly.

## Safety

Implementing this trait asserts that the type is a valid vector element for the `simd_cast` or
`simd_as` intrinsics.

Source: [`cast.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/cast.rs#L8).
