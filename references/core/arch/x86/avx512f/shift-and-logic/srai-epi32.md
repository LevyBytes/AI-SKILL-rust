# AVX-512F: shifting packed 32-bit integers right, keeping the sign, by a constant with `srai_epi32`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `srai_epi32`

```rust
/// Shift packed 32-bit integers in a right by imm8 while shifting in sign bits, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_srai_epi32&expand=5436)
#[target_feature(enable = "avx512f")]
pub fn _mm512_srai_epi32(a: __m512i, const IMM8: u32) -> __m512i;

/// Shift packed 32-bit integers in a right by imm8 while shifting in sign bits, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_srai_epi32&expand=5434)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_srai_epi32(
    src: __m512i,
    k: __mmask16,
    a: __m512i,
    const IMM8: u32,
) -> __m512i;

/// Shift packed 32-bit integers in a right by imm8 while shifting in sign bits, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_srai_epi32&expand=5435)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_srai_epi32(k: __mmask16, a: __m512i, const IMM8: u32) -> __m512i;

/// Shift packed 32-bit integers in a right by imm8 while shifting in sign bits, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_srai_epi32&expand=5431)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_srai_epi32(
    src: __m256i,
    k: __mmask8,
    a: __m256i,
    const IMM8: u32,
) -> __m256i;

/// Shift packed 32-bit integers in a right by imm8 while shifting in sign bits, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_srai_epi32&expand=5432)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_srai_epi32(k: __mmask8, a: __m256i, const IMM8: u32) -> __m256i;
```

```rust
/// Shift packed 32-bit integers in a right by imm8 while shifting in sign bits, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_srai_epi32&expand=5428)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_mask_srai_epi32(
    src: __m128i,
    k: __mmask8,
    a: __m128i,
    const IMM8: u32,
) -> __m128i;

/// Shift packed 32-bit integers in a right by imm8 while shifting in sign bits, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_srai_epi32&expand=5429)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_maskz_srai_epi32(k: __mmask8, a: __m128i, const IMM8: u32) -> __m128i;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L21365).
