# AVX-512BW: `srai_epi16`, arithmetic right shift by a constant

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `srai_epi16`

```rust
/// Shift packed 16-bit integers in a right by imm8 while shifting in sign bits, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_srai_epi16&expand=5427)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_srai_epi16(a: __m512i, const IMM8: u32) -> __m512i;

/// Shift packed 16-bit integers in a right by imm8 while shifting in sign bits, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_srai_epi16&expand=5425)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_mask_srai_epi16(
    src: __m512i,
    k: __mmask32,
    a: __m512i,
    const IMM8: u32,
) -> __m512i;

/// Shift packed 16-bit integers in a right by imm8 while shifting in sign bits, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_srai_epi16&expand=5426)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_maskz_srai_epi16(k: __mmask32, a: __m512i, const IMM8: u32) -> __m512i;

/// Shift packed 16-bit integers in a right by imm8 while shifting in sign bits, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_srai_epi16&expand=5422)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_mask_srai_epi16(
    src: __m256i,
    k: __mmask16,
    a: __m256i,
    const IMM8: u32,
) -> __m256i;

/// Shift packed 16-bit integers in a right by imm8 while shifting in sign bits, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_srai_epi16&expand=5423)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_maskz_srai_epi16(k: __mmask16, a: __m256i, const IMM8: u32) -> __m256i;
```

```rust
/// Shift packed 16-bit integers in a right by imm8 while shifting in sign bits, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_srai_epi16&expand=5419)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_mask_srai_epi16(
    src: __m128i,
    k: __mmask8,
    a: __m128i,
    const IMM8: u32,
) -> __m128i;

/// Shift packed 16-bit integers in a right by imm8 while shifting in sign bits, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_srai_epi16&expand=5420)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_maskz_srai_epi16(k: __mmask8, a: __m128i, const IMM8: u32) -> __m128i;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L7942).
