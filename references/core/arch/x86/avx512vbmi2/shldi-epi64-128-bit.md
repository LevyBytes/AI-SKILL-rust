# AVX-512 VBMI2: `shldi_epi64`, left shift of joined 64-bit pairs by a constant, 128-bit vectors

AVX-512 VBMI2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `shldi_epi64`

```rust
/// Concatenate packed 64-bit integers in a and b producing an intermediate 128-bit result. Shift the result left by imm8 bits, and store the upper 64-bits in dst).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_shldi_epi64&expand=5054)
#[target_feature(enable = "avx512vbmi2,avx512vl")]
pub fn _mm_shldi_epi64(a: __m128i, b: __m128i, const IMM8: i32) -> __m128i;

/// Concatenate packed 64-bit integers in a and b producing an intermediate 128-bit result. Shift the result left by imm8 bits, and store the upper 64-bits in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_shldi_epi64&expand=5052)
#[target_feature(enable = "avx512vbmi2,avx512vl")]
pub fn _mm_mask_shldi_epi64(
    src: __m128i,
    k: __mmask8,
    a: __m128i,
    b: __m128i,
    const IMM8: i32,
) -> __m128i;

/// Concatenate packed 64-bit integers in a and b producing an intermediate 128-bit result. Shift the result left by imm8 bits, and store the upper 64-bits in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_shldi_epi64&expand=5053)
#[target_feature(enable = "avx512vbmi2,avx512vl")]
pub fn _mm_maskz_shldi_epi64(
    k: __mmask8,
    a: __m128i,
    b: __m128i,
    const IMM8: i32,
) -> __m128i;
```

Source: [`avx512vbmi2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512vbmi2.rs#L1482).
