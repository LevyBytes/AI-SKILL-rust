# AVX: packed floats to `i32` with `_mm256_cvtps_epi32` and `_mm256_cvtpd_epi32`, and with truncation `_mm256_cvttps_epi32` and `_mm256_cvttpd_epi32`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtps_epi32`

```rust
/// Converts packed single-precision (32-bit) floating-point elements in `a`
/// to packed 32-bit integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtps_epi32)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm256_cvtps_epi32(a: __m256) -> __m256i;
```

## `cvtpd_epi32`

```rust
/// Converts packed double-precision (64-bit) floating-point elements in `a`
/// to packed 32-bit integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtpd_epi32)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm256_cvtpd_epi32(a: __m256d) -> __m128i;
```

## `cvttps_epi32`

```rust
/// Converts packed single-precision (32-bit) floating-point elements in `a`
/// to packed 32-bit integers with truncation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvttps_epi32)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm256_cvttps_epi32(a: __m256) -> __m256i;
```

## `cvttpd_epi32`

```rust
/// Converts packed double-precision (64-bit) floating-point elements in `a`
/// to packed 32-bit integers with truncation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvttpd_epi32)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm256_cvttpd_epi32(a: __m256d) -> __m128i;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L955).
