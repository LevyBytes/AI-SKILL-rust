# AVX-512 FP16: `abs_ph`, absolute value of packed half-precision elements

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `abs_ph`

```rust
/// Finds the absolute value of each packed half-precision (16-bit) floating-point element in v2, storing
/// the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_abs_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm_abs_ph(v2: __m128h) -> __m128h;

/// Finds the absolute value of each packed half-precision (16-bit) floating-point element in v2, storing
/// the result in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_abs_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm256_abs_ph(v2: __m256h) -> __m256h;

/// Finds the absolute value of each packed half-precision (16-bit) floating-point element in v2, storing
/// the result in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_abs_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_abs_ph(v2: __m512h) -> __m512h;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L4008).
