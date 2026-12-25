# AVX-512DQ: `extractf64x2_pd`, one 128-bit lane of `f64`

AVX-512DQ intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `extractf64x2_pd`

```rust
/// Extracts 128 bits (composed of 2 packed double-precision (64-bit) floating-point elements) from a,
/// selected with IMM8, and stores the result in dst.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_extractf64x2_pd&ig_expand=2949)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq,avx512vl")]
pub fn _mm256_extractf64x2_pd(a: __m256d, const IMM8: i32) -> __m128d;

/// Extracts 128 bits (composed of 2 packed double-precision (64-bit) floating-point elements) from a,
/// selected with IMM8, and stores the result in dst using writemask k (elements are copied from src
/// if the corresponding bit is not set).
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_extractf64x2_pd&ig_expand=2950)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq,avx512vl")]
pub fn _mm256_mask_extractf64x2_pd(
    src: __m128d,
    k: __mmask8,
    a: __m256d,
    const IMM8: i32,
) -> __m128d;

/// Extracts 128 bits (composed of 2 packed double-precision (64-bit) floating-point elements) from a,
/// selected with IMM8, and stores the result in dst using zeromask k (elements are zeroed out if the
/// corresponding bit is not set).
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_extractf64x2_pd&ig_expand=2951)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq,avx512vl")]
pub fn _mm256_maskz_extractf64x2_pd(k: __mmask8, a: __m256d, const IMM8: i32) -> __m128d;

/// Extracts 128 bits (composed of 2 packed double-precision (64-bit) floating-point elements) from a,
/// selected with IMM8, and stores the result in dst.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_extractf64x2_pd&ig_expand=2952)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq")]
pub fn _mm512_extractf64x2_pd(a: __m512d, const IMM8: i32) -> __m128d;
```

```rust
/// Extracts 128 bits (composed of 2 packed double-precision (64-bit) floating-point elements) from a,
/// selected with IMM8, and stores the result in dst using writemask k (elements are copied from src
/// if the corresponding bit is not set).
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_extractf64x2_pd&ig_expand=2953)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq")]
pub fn _mm512_mask_extractf64x2_pd(
    src: __m128d,
    k: __mmask8,
    a: __m512d,
    const IMM8: i32,
) -> __m128d;

/// Extracts 128 bits (composed of 2 packed double-precision (64-bit) floating-point elements) from a,
/// selected with IMM8, and stores the result in dst using zeromask k (elements are zeroed out if the
/// corresponding bit is not set).
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_extractf64x2_pd&ig_expand=2954)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq")]
pub fn _mm512_maskz_extractf64x2_pd(k: __mmask8, a: __m512d, const IMM8: i32) -> __m128d;
```

Source: [`avx512dq.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512dq.rs#L1511).
