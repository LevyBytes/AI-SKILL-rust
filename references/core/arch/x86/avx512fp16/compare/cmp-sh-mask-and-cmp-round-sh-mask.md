# AVX-512 FP16: `cmp_sh_mask` and `cmp_round_sh_mask`, scalar comparison into a mask

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `cmp_sh_mask`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b based on the comparison
/// operand specified by imm8, and store the result in mask vector k.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cmp_sh_mask)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_cmp_sh_mask(a: __m128h, b: __m128h, const IMM5: i32) -> __mmask8;

/// Compare the lower half-precision (16-bit) floating-point elements in a and b based on the comparison
/// operand specified by imm8, and store the result in mask vector k using zeromask k1.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_mask_cmp_sh_mask)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_mask_cmp_sh_mask(
    k1: __mmask8,
    a: __m128h,
    b: __m128h,
    const IMM5: i32,
) -> __mmask8;
```

## `cmp_round_sh_mask`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b based on the comparison
/// operand specified by imm8, and store the result in mask vector k. Exceptions can be suppressed by
/// passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cmp_round_sh_mask)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_cmp_round_sh_mask(
    a: __m128h,
    b: __m128h,
    const IMM5: i32,
    const SAE: i32,
) -> __mmask8;

/// Compare the lower half-precision (16-bit) floating-point elements in a and b based on the comparison
/// operand specified by imm8, and store the result in mask vector k using zeromask k1. Exceptions can be
/// suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_mask_cmp_round_sh_mask)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_mask_cmp_round_sh_mask(
    k1: __mmask8,
    a: __m128h,
    b: __m128h,
    const IMM5: i32,
    const SAE: i32,
) -> __mmask8;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L871).
