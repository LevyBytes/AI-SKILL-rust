# AVX-512F: taking a 128-bit block of floats out of a vector with `extractf32x4_ps`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `extractf32x4_ps`

```rust
/// Extract 128 bits (composed of 4 packed single-precision (32-bit) floating-point elements) from a, selected with imm8, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_extractf32x4_ps&expand=2442)
#[target_feature(enable = "avx512f")]
pub fn _mm512_extractf32x4_ps(a: __m512, const IMM8: i32) -> __m128;

/// Extract 128 bits (composed of 4 packed single-precision (32-bit) floating-point elements) from a, selected with imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_extractf32x4_ps&expand=2443)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_extractf32x4_ps(
    src: __m128,
    k: __mmask8,
    a: __m512,
    const IMM8: i32,
) -> __m128;

/// Extract 128 bits (composed of 4 packed single-precision (32-bit) floating-point elements) from a, selected with imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_extractf32x4_ps&expand=2444)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_extractf32x4_ps(k: __mmask8, a: __m512, const IMM8: i32) -> __m128;

/// Extract 128 bits (composed of 4 packed single-precision (32-bit) floating-point elements) from a, selected with imm8, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_extractf32x4_ps&expand=2439)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_extractf32x4_ps(a: __m256, const IMM8: i32) -> __m128;

/// Extract 128 bits (composed of 4 packed single-precision (32-bit) floating-point elements) from a, selected with imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_extractf32x4_ps&expand=2440)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_extractf32x4_ps(
    src: __m128,
    k: __mmask8,
    a: __m256,
    const IMM8: i32,
) -> __m128;
```

```rust
/// Extract 128 bits (composed of 4 packed single-precision (32-bit) floating-point elements) from a, selected with imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_extractf32x4_ps&expand=2441)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_extractf32x4_ps(k: __mmask8, a: __m256, const IMM8: i32) -> __m128;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L25700).
