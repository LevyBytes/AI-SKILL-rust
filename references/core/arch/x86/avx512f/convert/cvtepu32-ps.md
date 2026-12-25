# AVX-512F: converting unsigned 32-bit integers to single-precision floats with `cvtepu32_ps`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtepu32_ps`

```rust
/// Convert packed unsigned 32-bit integers in a to packed single-precision (32-bit) floating-point elements, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_cvtepu32_ps&expand=1583)
#[target_feature(enable = "avx512f")]
pub fn _mm512_cvtepu32_ps(a: __m512i) -> __m512;

/// Convert packed unsigned 32-bit integers in a to packed single-precision (32-bit) floating-point elements, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_cvtepu32_ps&expand=1584)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_cvtepu32_ps(src: __m512, k: __mmask16, a: __m512i) -> __m512;

/// Convert packed unsigned 32-bit integers in a to packed single-precision (32-bit) floating-point elements, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_cvtepu32_ps&expand=1585)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_cvtepu32_ps(k: __mmask16, a: __m512i) -> __m512;

/// Convert packed unsigned 32-bit integers in a to packed single-precision (32-bit) floating-point elements, and store the results in dst.
///
/// Due to an omission by Intel, these intrinsics are not documented in the Intrinsics Guide.
/// Documentation on them can be found in the [Intel Software Development Manual](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html).
// Nightly-only: `stdarch_x86_avx512_vl_u32_to_f32_conversions`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512f,avx512vl")]
pub const fn _mm256_cvtepu32_ps(a: __m256i) -> __m256;

/// Convert packed unsigned 32-bit integers in a to packed single-precision (32-bit) floating-point elements, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// Due to an omission by Intel, these intrinsics are not documented in the Intrinsics Guide.
/// Documentation on them can be found in the [Intel Software Development Manual](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html).
// Nightly-only: `stdarch_x86_avx512_vl_u32_to_f32_conversions`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512f,avx512vl")]
pub const fn _mm256_mask_cvtepu32_ps(src: __m256, k: __mmask8, a: __m256i) -> __m256;
```

```rust
/// Convert packed unsigned 32-bit integers in a to packed single-precision (32-bit) floating-point elements, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// Due to an omission by Intel, these intrinsics are not documented in the Intrinsics Guide.
/// Documentation on them can be found in the [Intel Software Development Manual](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html).
// Nightly-only: `stdarch_x86_avx512_vl_u32_to_f32_conversions`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512f,avx512vl")]
pub const fn _mm256_maskz_cvtepu32_ps(k: __mmask8, a: __m256i) -> __m256;

/// Convert packed unsigned 32-bit integers in a to packed single-precision (32-bit) floating-point elements, and store the results in dst.
///
/// Due to an omission by Intel, these intrinsics are not documented in the Intrinsics Guide.
/// Documentation on them can be found in the [Intel Software Development Manual](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html).
// Nightly-only: `stdarch_x86_avx512_vl_u32_to_f32_conversions`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512f,avx512vl")]
pub const fn _mm_cvtepu32_ps(a: __m128i) -> __m128;

/// Convert packed unsigned 32-bit integers in a to packed single-precision (32-bit) floating-point elements, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
/// Bits 4 through 7 of k are ignored.
///
/// Due to an omission by Intel, these intrinsics are not documented in the Intrinsics Guide.
/// Documentation on them can be found in the [Intel Software Development Manual](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html).
// Nightly-only: `stdarch_x86_avx512_vl_u32_to_f32_conversions`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512f,avx512vl")]
pub const fn _mm_mask_cvtepu32_ps(src: __m128, k: __mmask8, a: __m128i) -> __m128;

/// Convert packed unsigned 32-bit integers in a to packed single-precision (32-bit) floating-point elements, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
/// Bits 4 through 7 of k are ignored.
///
/// Due to an omission by Intel, these intrinsics are not documented in the Intrinsics Guide.
/// Documentation on them can be found in the [Intel Software Development Manual](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html).
// Nightly-only: `stdarch_x86_avx512_vl_u32_to_f32_conversions`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512f,avx512vl")]
pub const fn _mm_maskz_cvtepu32_ps(k: __mmask8, a: __m128i) -> __m128;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L13057).
