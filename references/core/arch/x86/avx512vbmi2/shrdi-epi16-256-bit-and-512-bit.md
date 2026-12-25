# AVX-512 VBMI2: `shrdi_epi16`, right shift of joined 16-bit pairs by a constant, 256-bit and 512-bit vectors

AVX-512 VBMI2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `shrdi_epi16`

```rust
/// Concatenate packed 16-bit integers in b and a producing an intermediate 32-bit result. Shift the result right by imm8 bits, and store the lower 16-bits in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_shrdi_epi16&expand=5096)
#[target_feature(enable = "avx512vbmi2")]
pub fn _mm512_shrdi_epi16(a: __m512i, b: __m512i, const IMM8: i32) -> __m512i;

/// Concatenate packed 16-bit integers in b and a producing an intermediate 32-bit result. Shift the result right by imm8 bits, and store the lower 16-bits in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_shrdi_epi16&expand=5094)
#[target_feature(enable = "avx512vbmi2")]
pub fn _mm512_mask_shrdi_epi16(
    src: __m512i,
    k: __mmask32,
    a: __m512i,
    b: __m512i,
    const IMM8: i32,
) -> __m512i;

/// Concatenate packed 16-bit integers in b and a producing an intermediate 32-bit result. Shift the result right by imm8 bits, and store the lower 16-bits in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_shrdi_epi16&expand=5095)
#[target_feature(enable = "avx512vbmi2")]
pub fn _mm512_maskz_shrdi_epi16(
    k: __mmask32,
    a: __m512i,
    b: __m512i,
    const IMM8: i32,
) -> __m512i;

/// Concatenate packed 16-bit integers in b and a producing an intermediate 32-bit result. Shift the result right by imm8 bits, and store the lower 16-bits in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_shrdi_epi16&expand=5093)
#[target_feature(enable = "avx512vbmi2,avx512vl")]
pub fn _mm256_shrdi_epi16(a: __m256i, b: __m256i, const IMM8: i32) -> __m256i;
```

```rust
/// Concatenate packed 16-bit integers in b and a producing an intermediate 32-bit result. Shift the result right by imm8 bits, and store the lower 16-bits in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_shrdi_epi16&expand=5091)
#[target_feature(enable = "avx512vbmi2,avx512vl")]
pub fn _mm256_mask_shrdi_epi16(
    src: __m256i,
    k: __mmask16,
    a: __m256i,
    b: __m256i,
    const IMM8: i32,
) -> __m256i;

/// Concatenate packed 16-bit integers in b and a producing an intermediate 32-bit result. Shift the result right by imm8 bits, and store the lower 16-bits in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_shrdi_epi16&expand=5092)
#[target_feature(enable = "avx512vbmi2,avx512vl")]
pub fn _mm256_maskz_shrdi_epi16(
    k: __mmask16,
    a: __m256i,
    b: __m256i,
    const IMM8: i32,
) -> __m256i;
```

Source: [`avx512vbmi2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512vbmi2.rs#L2223).
