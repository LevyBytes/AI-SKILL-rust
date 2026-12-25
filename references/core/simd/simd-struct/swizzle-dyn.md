# `Simd`: `swizzle_dyn`

```rust
pub fn swizzle_dyn(self, idxs: Simd<u8, N>) -> Self
```

`impl<const N: usize> Simd<u8, N>`. Nightly-only: `portable_simd`.

Swizzle a vector of bytes according to the index vector.
Indices within range select the appropriate byte.
Indices "out of bounds" instead select 0.

Note that the current implementation is selected during build-time
of the standard library, so `cargo build -Zbuild-std` may be necessary
to unlock better performance, especially for larger vectors.
A planned compiler improvement will enable using `#[target_feature]` instead.

Source: [`swizzle_dyn.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/swizzle_dyn.rs#L18).
