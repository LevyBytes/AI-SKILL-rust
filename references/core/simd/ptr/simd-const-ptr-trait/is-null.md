# `SimdConstPtr`: `is_null`

```rust
fn is_null(self) -> Self::Mask
```

Required. Nightly-only: `portable_simd`.

Returns `true` for each element that is null.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/ptr/const_ptr.rs#L21).
