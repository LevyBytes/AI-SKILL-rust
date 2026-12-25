# SSE2: `NaN` tests `_mm_cmpord_pd`, `_mm_cmpord_sd`, `_mm_cmpunord_pd` and `_mm_cmpunord_sd`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cmpord_pd`

```rust
/// Compares corresponding elements in `a` and `b` to see if neither is `NaN`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpord_pd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpord_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmpord_sd`

```rust
/// Returns a new vector with the low element of `a` replaced by the result
/// of comparing both of the lower elements of `a` and `b` to `NaN`. If
/// neither are equal to `NaN` then `0xFFFFFFFFFFFFFFFF` is used and `0`
/// otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpord_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpord_sd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmpunord_pd`

```rust
/// Compares corresponding elements in `a` and `b` to see if either is `NaN`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpunord_pd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpunord_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmpunord_sd`

```rust
/// Returns a new vector with the low element of `a` replaced by the result of
/// comparing both of the lower elements of `a` and `b` to `NaN`. If either is
/// equal to `NaN` then `0xFFFFFFFFFFFFFFFF` is used and `0` otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpunord_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpunord_sd(a: __m128d, b: __m128d) -> __m128d;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L2234).
