# SSE2: square roots with `_mm_sqrt_pd` and `_mm_sqrt_sd`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `sqrt_pd`

```rust
/// Returns a new vector with the square root of each of the values in `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_sqrt_pd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_sqrt_pd(a: __m128d) -> __m128d;
```

## `sqrt_sd`

```rust
/// Returns a new vector with the low element of `a` replaced by the square
/// root of the lower element `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_sqrt_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_sqrt_sd(a: __m128d, b: __m128d) -> __m128d;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L1930).
