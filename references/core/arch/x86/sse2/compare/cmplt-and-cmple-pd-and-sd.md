# SSE2: `f64` less-than compares `_mm_cmplt_pd`, `_mm_cmplt_sd`, `_mm_cmple_pd` and `_mm_cmple_sd`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cmplt_pd`

```rust
/// Compares corresponding elements in `a` and `b` for less-than.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmplt_pd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmplt_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmplt_sd`

```rust
/// Returns a new vector with the low element of `a` replaced by the less-than
/// comparison of the lower elements of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmplt_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmplt_sd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmple_pd`

```rust
/// Compares corresponding elements in `a` and `b` for less-than-or-equal
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmple_pd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmple_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmple_sd`

```rust
/// Returns a new vector with the low element of `a` replaced by the
/// less-than-or-equal comparison of the lower elements of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmple_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmple_sd(a: __m128d, b: __m128d) -> __m128d;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L2190).
