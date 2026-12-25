# AVX-512 FP16: `cmp_ph_mask`, packed comparison into a mask

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `cmp_ph_mask`

```rust
/// Compare packed half-precision (16-bit) floating-point elements in a and b based on the comparison
/// operand specified by imm8, and store the results in mask vector k.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cmp_ph_mask)
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm_cmp_ph_mask(a: __m128h, b: __m128h, const IMM5: i32) -> __mmask8;

/// Compare packed half-precision (16-bit) floating-point elements in a and b based on the comparison
/// operand specified by imm8, and store the results in mask vector k using zeromask k (elements are
/// zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_mask_cmp_ph_mask)
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm_mask_cmp_ph_mask(
    k1: __mmask8,
    a: __m128h,
    b: __m128h,
    const IMM5: i32,
) -> __mmask8;

/// Compare packed half-precision (16-bit) floating-point elements in a and b based on the comparison
/// operand specified by imm8, and store the results in mask vector k.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_cmp_ph_mask)
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm256_cmp_ph_mask(a: __m256h, b: __m256h, const IMM5: i32) -> __mmask16;

/// Compare packed half-precision (16-bit) floating-point elements in a and b based on the comparison
/// operand specified by imm8, and store the results in mask vector k using zeromask k (elements are
/// zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_mask_cmp_ph_mask)
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm256_mask_cmp_ph_mask(
    k1: __mmask16,
    a: __m256h,
    b: __m256h,
    const IMM5: i32,
) -> __mmask16;
```

```rust
/// Compare packed half-precision (16-bit) floating-point elements in a and b based on the comparison
/// operand specified by imm8, and store the results in mask vector k.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_cmp_ph_mask)
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_cmp_ph_mask(a: __m512h, b: __m512h, const IMM5: i32) -> __mmask32;

/// Compare packed half-precision (16-bit) floating-point elements in a and b based on the comparison
/// operand specified by imm8, and store the results in mask vector k using zeromask k (elements are
/// zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_mask_cmp_ph_mask)
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_mask_cmp_ph_mask(
    k1: __mmask32,
    a: __m512h,
    b: __m512h,
    const IMM5: i32,
) -> __mmask32;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L706).
