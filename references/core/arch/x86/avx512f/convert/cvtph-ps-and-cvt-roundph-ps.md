# AVX-512F: converting half-precision to single-precision floats with `cvtph_ps` and `cvt_roundph_ps`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtph_ps`

```rust
/// Convert packed half-precision (16-bit) floating-point elements in a to packed single-precision (32-bit) floating-point elements, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_cvtph_ps&expand=1723)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_cvtph_ps(a: __m256i) -> __m512;

/// Convert packed half-precision (16-bit) floating-point elements in a to packed single-precision (32-bit) floating-point elements, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_cvtph_ps&expand=1724)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_cvtph_ps(src: __m512, k: __mmask16, a: __m256i) -> __m512;

/// Convert packed half-precision (16-bit) floating-point elements in a to packed single-precision (32-bit) floating-point elements, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_cvtph_ps&expand=1725)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_cvtph_ps(k: __mmask16, a: __m256i) -> __m512;

/// Convert packed half-precision (16-bit) floating-point elements in a to packed single-precision (32-bit) floating-point elements, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_cvtph_ps&expand=1721)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_cvtph_ps(src: __m256, k: __mmask8, a: __m128i) -> __m256;

/// Convert packed half-precision (16-bit) floating-point elements in a to packed single-precision (32-bit) floating-point elements, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_cvtph_ps&expand=1722)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_cvtph_ps(k: __mmask8, a: __m128i) -> __m256;
```

```rust
/// Convert packed half-precision (16-bit) floating-point elements in a to packed single-precision (32-bit) floating-point elements, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_cvtph_ps&expand=1718)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_mask_cvtph_ps(src: __m128, k: __mmask8, a: __m128i) -> __m128;

/// Convert packed half-precision (16-bit) floating-point elements in a to packed single-precision (32-bit) floating-point elements, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_cvtph_ps&expand=1719)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_maskz_cvtph_ps(k: __mmask8, a: __m128i) -> __m128;
```

## `cvt_roundph_ps`

```rust
/// Convert packed half-precision (16-bit) floating-point elements in a to packed single-precision (32-bit) floating-point elements, and store the results in dst.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_cvt_roundph_ps&expand=1332)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_cvt_roundph_ps(a: __m256i, const SAE: i32) -> __m512;

/// Convert packed half-precision (16-bit) floating-point elements in a to packed single-precision (32-bit) floating-point elements, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_cvt_roundph_ps&expand=1333)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_cvt_roundph_ps(
    src: __m512,
    k: __mmask16,
    a: __m256i,
    const SAE: i32,
) -> __m512;

/// Convert packed half-precision (16-bit) floating-point elements in a to packed single-precision (32-bit) floating-point elements, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_cvt_roundph_ps&expand=1334)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_cvt_roundph_ps(k: __mmask16, a: __m256i, const SAE: i32) -> __m512;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L15985).
