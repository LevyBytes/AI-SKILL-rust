# AVX-512F: comparing the lowest double-precision float into a mask with `cmp_sd_mask` and `cmp_round_sd_mask`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cmp_sd_mask`

```rust
/// Compare the lower double-precision (64-bit) floating-point element in a and b based on the comparison operand specified by imm8, and store the result in mask vector k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmp_sd_mask&expand=760)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_cmp_sd_mask(a: __m128d, b: __m128d, const IMM8: i32) -> __mmask8;

/// Compare the lower double-precision (64-bit) floating-point element in a and b based on the comparison operand specified by imm8, and store the result in mask vector k using zeromask k1 (the element is zeroed out when mask bit 0 is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_cmp_sd_mask&expand=761)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_mask_cmp_sd_mask(
    k1: __mmask8,
    a: __m128d,
    b: __m128d,
    const IMM8: i32,
) -> __mmask8;
```

## `cmp_round_sd_mask`

```rust
/// Compare the lower double-precision (64-bit) floating-point element in a and b based on the comparison operand specified by imm8, and store the result in mask vector k.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmp_round_sd_mask&expand=755)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_cmp_round_sd_mask(
    a: __m128d,
    b: __m128d,
    const IMM5: i32,
    const SAE: i32,
) -> __mmask8;

/// Compare the lower double-precision (64-bit) floating-point element in a and b based on the comparison operand specified by imm8, and store the result in mask vector k using zeromask k1 (the element is zeroed out when mask bit 0 is not set).\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_cmp_round_sd_mask&expand=756)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_mask_cmp_round_sd_mask(
    k1: __mmask8,
    a: __m128d,
    b: __m128d,
    const IMM5: i32,
    const SAE: i32,
) -> __mmask8;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L32170).
