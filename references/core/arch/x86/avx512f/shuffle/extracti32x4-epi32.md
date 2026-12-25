# AVX-512F: taking a 128-bit block of integers out of a vector with `extracti32x4_epi32`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `extracti32x4_epi32`

```rust
/// Extract 128 bits (composed of 4 packed 32-bit integers) from a, selected with IMM2, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_extracti32x4_epi32&expand=2461)
#[target_feature(enable = "avx512f")]
pub fn _mm512_extracti32x4_epi32(a: __m512i, const IMM2: i32) -> __m128i;

/// Extract 128 bits (composed of 4 packed 32-bit integers) from a, selected with IMM2, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_extracti32x4_epi32&expand=2462)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_extracti32x4_epi32(
    src: __m128i,
    k: __mmask8,
    a: __m512i,
    const IMM2: i32,
) -> __m128i;

/// Extract 128 bits (composed of 4 packed 32-bit integers) from a, selected with IMM2, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_extracti32x4_epi32&expand=2463)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_extracti32x4_epi32(
    k: __mmask8,
    a: __m512i,
    const IMM2: i32,
) -> __m128i;

/// Extract 128 bits (composed of 4 packed 32-bit integers) from a, selected with IMM1, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_extracti32x4_epi32&expand=2458)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_extracti32x4_epi32(a: __m256i, const IMM1: i32) -> __m128i;
```

```rust
/// Extract 128 bits (composed of 4 packed 32-bit integers) from a, selected with IMM1, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_extracti32x4_epi32&expand=2459)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_extracti32x4_epi32(
    src: __m128i,
    k: __mmask8,
    a: __m256i,
    const IMM1: i32,
) -> __m128i;

/// Extract 128 bits (composed of 4 packed 32-bit integers) from a, selected with IMM1, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_extracti32x4_epi32&expand=2460)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_extracti32x4_epi32(
    k: __mmask8,
    a: __m256i,
    const IMM1: i32,
) -> __m128i;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L25939).
