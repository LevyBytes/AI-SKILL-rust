# SSE2: `f64` greater-than compares `_mm_cmpgt_pd`, `_mm_cmpgt_sd`, `_mm_cmpge_pd` and `_mm_cmpge_sd`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cmpgt_pd`

```rust
/// Compares corresponding elements in `a` and `b` for greater-than.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpgt_pd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpgt_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmpgt_sd`

```rust
/// Returns a new vector with the low element of `a` replaced by the
/// greater-than comparison of the lower elements of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpgt_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpgt_sd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmpge_pd`

```rust
/// Compares corresponding elements in `a` and `b` for greater-than-or-equal.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpge_pd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpge_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmpge_sd`

```rust
/// Returns a new vector with the low element of `a` replaced by the
/// greater-than-or-equal comparison of the lower elements of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpge_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpge_sd(a: __m128d, b: __m128d) -> __m128d;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L2212).
