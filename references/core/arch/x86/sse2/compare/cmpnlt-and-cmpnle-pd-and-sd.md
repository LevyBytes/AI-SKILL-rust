# SSE2: `f64` not-less-than compares `_mm_cmpnlt_pd`, `_mm_cmpnlt_sd`, `_mm_cmpnle_pd` and `_mm_cmpnle_sd`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cmpnlt_pd`

```rust
/// Compares corresponding elements in `a` and `b` for not-less-than.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpnlt_pd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpnlt_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmpnlt_sd`

```rust
/// Returns a new vector with the low element of `a` replaced by the
/// not-less-than comparison of the lower elements of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpnlt_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpnlt_sd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmpnle_pd`

```rust
/// Compares corresponding elements in `a` and `b` for not-less-than-or-equal.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpnle_pd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpnle_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmpnle_sd`

```rust
/// Returns a new vector with the low element of `a` replaced by the
/// not-less-than-or-equal comparison of the lower elements of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpnle_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpnle_sd(a: __m128d, b: __m128d) -> __m128d;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L2267).
