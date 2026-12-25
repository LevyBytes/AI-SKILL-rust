# AVX-512 FP16: `mul_ph`, multiplication of packed half-precision elements

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `mul_ph`

```rust
/// Multiply packed half-precision (16-bit) floating-point elements in a and b, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_mul_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm_mul_ph(a: __m128h, b: __m128h) -> __m128h;

/// Multiply packed half-precision (16-bit) floating-point elements in a and b, and store the results in dst using
/// writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_mask_mul_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm_mask_mul_ph(src: __m128h, k: __mmask8, a: __m128h, b: __m128h) -> __m128h;

/// Multiply packed half-precision (16-bit) floating-point elements in a and b, and store the results in dst using
/// zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_maskz_mul_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm_maskz_mul_ph(k: __mmask8, a: __m128h, b: __m128h) -> __m128h;

/// Multiply packed half-precision (16-bit) floating-point elements in a and b, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_mul_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm256_mul_ph(a: __m256h, b: __m256h) -> __m256h;

/// Multiply packed half-precision (16-bit) floating-point elements in a and b, and store the results in dst using
/// writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_mask_mul_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm256_mask_mul_ph(src: __m256h, k: __mmask16, a: __m256h, b: __m256h) -> __m256h;
```

```rust
/// Multiply packed half-precision (16-bit) floating-point elements in a and b, and store the results in dst using
/// zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_maskz_mul_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm256_maskz_mul_ph(k: __mmask16, a: __m256h, b: __m256h) -> __m256h;

/// Multiply packed half-precision (16-bit) floating-point elements in a and b, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_mul_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_mul_ph(a: __m512h, b: __m512h) -> __m512h;

/// Multiply packed half-precision (16-bit) floating-point elements in a and b, and store the results in dst using
/// writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_mask_mul_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_mask_mul_ph(src: __m512h, k: __mmask32, a: __m512h, b: __m512h) -> __m512h;

/// Multiply packed half-precision (16-bit) floating-point elements in a and b, and store the results in dst using
/// zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_maskz_mul_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_maskz_mul_ph(k: __mmask32, a: __m512h, b: __m512h) -> __m512h;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L2014).
