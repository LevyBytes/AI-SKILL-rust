# FMA: `a * b - c` with `_mm_fmsub_pd`, `_mm_fmsub_ps`, `_mm_fmsub_sd`, `_mm_fmsub_ss`, `_mm256_fmsub_pd` and `_mm256_fmsub_ps`

FMA intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`.

## `fmsub_pd`

```rust
/// Multiplies packed double-precision (64-bit) floating-point elements in `a`
/// and `b`, and subtract packed elements in `c` from the intermediate result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_fmsub_pd)
#[target_feature(enable = "fma")]
pub fn _mm_fmsub_pd(a: __m128d, b: __m128d, c: __m128d) -> __m128d;

/// Multiplies packed double-precision (64-bit) floating-point elements in `a`
/// and `b`, and subtract packed elements in `c` from the intermediate result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_fmsub_pd)
#[target_feature(enable = "fma")]
pub fn _mm256_fmsub_pd(a: __m256d, b: __m256d, c: __m256d) -> __m256d;
```

## `fmsub_ps`

```rust
/// Multiplies packed single-precision (32-bit) floating-point elements in `a`
/// and `b`, and subtract packed elements in `c` from the intermediate result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_fmsub_ps)
#[target_feature(enable = "fma")]
pub fn _mm_fmsub_ps(a: __m128, b: __m128, c: __m128) -> __m128;

/// Multiplies packed single-precision (32-bit) floating-point elements in `a`
/// and `b`, and subtract packed elements in `c` from the intermediate result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_fmsub_ps)
#[target_feature(enable = "fma")]
pub fn _mm256_fmsub_ps(a: __m256, b: __m256, c: __m256) -> __m256;
```

## `fmsub_sd`

```rust
/// Multiplies the lower double-precision (64-bit) floating-point elements in
/// `a` and `b`, and subtract the lower element in `c` from the intermediate
/// result. Store the result in the lower element of the returned value, and
/// copy the upper element from `a` to the upper elements of the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_fmsub_sd)
#[target_feature(enable = "fma")]
pub fn _mm_fmsub_sd(a: __m128d, b: __m128d, c: __m128d) -> __m128d;
```

## `fmsub_ss`

```rust
/// Multiplies the lower single-precision (32-bit) floating-point elements in
/// `a` and `b`,  and subtract the lower element in `c` from the intermediate
/// result. Store the result in the lower element of the returned value, and
/// copy the 3 upper elements from `a` to the upper elements of the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_fmsub_ss)
#[target_feature(enable = "fma")]
pub fn _mm_fmsub_ss(a: __m128, b: __m128, c: __m128) -> __m128;
```

Source: [`fma.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/fma.rs#L203).
