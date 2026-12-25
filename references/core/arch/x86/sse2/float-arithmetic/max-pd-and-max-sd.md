# SSE2: larger of two doubles with `_mm_max_pd` and `_mm_max_sd`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `max_pd`

```rust
/// Returns a new vector with the maximum values from corresponding elements in
/// `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_max_pd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_max_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `max_sd`

```rust
/// Returns a new vector with the low element of `a` replaced by the maximum
/// of the lower elements of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_max_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_max_sd(a: __m128d, b: __m128d) -> __m128d;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L1857).
