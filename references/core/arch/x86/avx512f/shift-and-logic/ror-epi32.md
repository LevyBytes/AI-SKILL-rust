# AVX-512F: rotating packed 32-bit integers right by a constant with `ror_epi32`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `ror_epi32`

```rust
/// Rotate the bits in each packed 32-bit integer in a to the right by the number of bits specified in imm8, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_ror_epi32&expand=4721)
#[target_feature(enable = "avx512f")]
pub fn _mm512_ror_epi32(a: __m512i, const IMM8: i32) -> __m512i;

/// Rotate the bits in each packed 32-bit integer in a to the right by the number of bits specified in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_ror_epi32&expand=4719)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_ror_epi32(
    src: __m512i,
    k: __mmask16,
    a: __m512i,
    const IMM8: i32,
) -> __m512i;

/// Rotate the bits in each packed 32-bit integer in a to the right by the number of bits specified in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_ror_epi32&expand=4720)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_ror_epi32(k: __mmask16, a: __m512i, const IMM8: i32) -> __m512i;

/// Rotate the bits in each packed 32-bit integer in a to the right by the number of bits specified in imm8, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_ror_epi32&expand=4718)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_ror_epi32(a: __m256i, const IMM8: i32) -> __m256i;

/// Rotate the bits in each packed 32-bit integer in a to the right by the number of bits specified in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_ror_epi32&expand=4716)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_ror_epi32(
    src: __m256i,
    k: __mmask8,
    a: __m256i,
    const IMM8: i32,
) -> __m256i;
```

```rust
/// Rotate the bits in each packed 32-bit integer in a to the right by the number of bits specified in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_ror_epi32&expand=4717)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_ror_epi32(k: __mmask8, a: __m256i, const IMM8: i32) -> __m256i;

/// Rotate the bits in each packed 32-bit integer in a to the right by the number of bits specified in imm8, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_ror_epi32&expand=4715)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_ror_epi32(a: __m128i, const IMM8: i32) -> __m128i;

/// Rotate the bits in each packed 32-bit integer in a to the right by the number of bits specified in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_ror_epi32&expand=4713)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_mask_ror_epi32(
    src: __m128i,
    k: __mmask8,
    a: __m128i,
    const IMM8: i32,
) -> __m128i;

/// Rotate the bits in each packed 32-bit integer in a to the right by the number of bits specified in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_ror_epi32&expand=4714)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_maskz_ror_epi32(k: __mmask8, a: __m128i, const IMM8: i32) -> __m128i;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L19739).
