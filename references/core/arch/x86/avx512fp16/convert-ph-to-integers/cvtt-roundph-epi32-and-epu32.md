# AVX-512 FP16: `cvtt_roundph_epi32` and `cvtt_roundph_epu32`, truncation with exception control

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `cvtt_roundph_epi32`

```rust
/// Convert packed half-precision (16-bit) floating-point elements in a to packed 32-bit integers with truncation, and
/// store the results in dst.
///
/// Exceptions can be suppressed by passing `_MM_FROUND_NO_EXC` in the `sae` parameter.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_cvtt_roundph_epi32)
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_cvtt_roundph_epi32(a: __m256h, const SAE: i32) -> __m512i;

/// Convert packed half-precision (16-bit) floating-point elements in a to packed 32-bit integers with truncation, and
/// store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// Exceptions can be suppressed by passing `_MM_FROUND_NO_EXC` in the `sae` parameter.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_mask_cvtt_roundph_epi32)
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_mask_cvtt_roundph_epi32(
    src: __m512i,
    k: __mmask16,
    a: __m256h,
    const SAE: i32,
) -> __m512i;

/// Convert packed half-precision (16-bit) floating-point elements in a to packed 32-bit integers with truncation, and
/// store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// Exceptions can be suppressed by passing `_MM_FROUND_NO_EXC` in the `sae` parameter.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_maskz_cvtt_roundph_epi32)
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_maskz_cvtt_roundph_epi32(
    k: __mmask16,
    a: __m256h,
    const SAE: i32,
) -> __m512i;
```

## `cvtt_roundph_epu32`

```rust
/// Convert packed half-precision (16-bit) floating-point elements in a to packed 32-bit unsigned integers with truncation, and
/// store the results in dst.
///
/// Exceptions can be suppressed by passing `_MM_FROUND_NO_EXC` in the `sae` parameter.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_cvtt_roundph_epu32)
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_cvtt_roundph_epu32(a: __m256h, const SAE: i32) -> __m512i;

/// Convert packed half-precision (16-bit) floating-point elements in a to packed 32-bit unsigned integers with truncation, and
/// store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// Exceptions can be suppressed by passing `_MM_FROUND_NO_EXC` in the `sae` parameter.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_mask_cvtt_roundph_epu32)
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_mask_cvtt_roundph_epu32(
    src: __m512i,
    k: __mmask16,
    a: __m256h,
    const SAE: i32,
) -> __m512i;

/// Convert packed half-precision (16-bit) floating-point elements in a to packed 32-bit unsigned integers with truncation, and
/// store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// Exceptions can be suppressed by passing `_MM_FROUND_NO_EXC` in the `sae` parameter.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_maskz_cvtt_roundph_epu32)
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_maskz_cvtt_roundph_epu32(
    k: __mmask16,
    a: __m256h,
    const SAE: i32,
) -> __m512i;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L14888).
