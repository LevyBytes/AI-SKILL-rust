# AVX-512 FP16: `cmp_round_ph_mask`, 512-bit comparison with exception control

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `cmp_round_ph_mask`

```rust
/// Compare packed half-precision (16-bit) floating-point elements in a and b based on the comparison
/// operand specified by imm8, and store the results in mask vector k.
///
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_cmp_round_ph_mask)
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_cmp_round_ph_mask(
    a: __m512h,
    b: __m512h,
    const IMM5: i32,
    const SAE: i32,
) -> __mmask32;

/// Compare packed half-precision (16-bit) floating-point elements in a and b based on the comparison
/// operand specified by imm8, and store the results in mask vector k using zeromask k (elements are
/// zeroed out when the corresponding mask bit is not set).
///
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_mask_cmp_round_ph_mask)
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_mask_cmp_round_ph_mask(
    k1: __mmask32,
    a: __m512h,
    b: __m512h,
    const IMM5: i32,
    const SAE: i32,
) -> __mmask32;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L797).
