# SSE2: `f64` equality compares `_mm_cmpeq_pd`, `_mm_cmpeq_sd`, `_mm_cmpneq_pd` and `_mm_cmpneq_sd`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cmpeq_pd`

```rust
/// Compares corresponding elements in `a` and `b` for equality.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpeq_pd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpeq_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmpeq_sd`

```rust
/// Returns a new vector with the low element of `a` replaced by the equality
/// comparison of the lower elements of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpeq_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpeq_sd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmpneq_pd`

```rust
/// Compares corresponding elements in `a` and `b` for not-equal.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpneq_pd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpneq_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `cmpneq_sd`

```rust
/// Returns a new vector with the low element of `a` replaced by the not-equal
/// comparison of the lower elements of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmpneq_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cmpneq_sd(a: __m128d, b: __m128d) -> __m128d;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L2179).
