# `Mask`: `splat`

```rust
pub const fn splat(value: bool) -> Self
```

`impl<T, const N: usize> Mask<T, N> where T: MaskElement`. Nightly-only: `portable_simd`; const is nightly-only: `portable_simd`.

Constructs a mask by setting all elements to the given value.

Source: [`masks.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/masks.rs#L151).
