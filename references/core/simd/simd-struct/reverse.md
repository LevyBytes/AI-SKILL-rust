# `Simd`: `reverse`

```rust
#[must_use = "method returns a new vector and does not mutate the original inputs"]
pub fn reverse(self) -> Self
```

`impl<T, const N: usize> Simd<T, N> where T: SimdElement`. Nightly-only: `portable_simd`.

Reverse the order of the elements in the vector.

Source: [`swizzle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/swizzle.rs#L189).
