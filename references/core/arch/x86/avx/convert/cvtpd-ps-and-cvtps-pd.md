# AVX: between `f32` and `f64` with `_mm256_cvtpd_ps` and `_mm256_cvtps_pd`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtpd_ps`

```rust
/// Converts packed double-precision (64-bit) floating-point elements in `a`
/// to packed single-precision (32-bit) floating-point elements.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtpd_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_cvtpd_ps(a: __m256d) -> __m128;
```

## `cvtps_pd`

```rust
/// Converts packed single-precision (32-bit) floating-point elements in `a`
/// to packed double-precision (64-bit) floating-point elements.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtps_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_cvtps_pd(a: __m128) -> __m256d;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L943).
