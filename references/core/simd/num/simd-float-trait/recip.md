# `SimdFloat`: `recip`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn recip(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Takes the reciprocal (inverse) of each element, `1/x`.

Source: [`float.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/float.rs#L81).
