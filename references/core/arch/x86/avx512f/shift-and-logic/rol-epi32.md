# AVX-512F: rotating packed 32-bit integers left by a constant with `rol_epi32`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `rol_epi32`

```rust
/// Rotate the bits in each packed 32-bit integer in a to the left by the number of bits specified in imm8, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_rol_epi32&expand=4685)
#[target_feature(enable = "avx512f")]
pub fn _mm512_rol_epi32(a: __m512i, const IMM8: i32) -> __m512i;

/// Rotate the bits in each packed 32-bit integer in a to the left by the number of bits specified in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_rol_epi32&expand=4683)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_rol_epi32(
    src: __m512i,
    k: __mmask16,
    a: __m512i,
    const IMM8: i32,
) -> __m512i;

/// Rotate the bits in each packed 32-bit integer in a to the left by the number of bits specified in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_rol_epi32&expand=4684)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_rol_epi32(k: __mmask16, a: __m512i, const IMM8: i32) -> __m512i;

/// Rotate the bits in each packed 32-bit integer in a to the left by the number of bits specified in imm8, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_rol_epi32&expand=4682)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_rol_epi32(a: __m256i, const IMM8: i32) -> __m256i;

/// Rotate the bits in each packed 32-bit integer in a to the left by the number of bits specified in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_rol_epi32&expand=4680)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_rol_epi32(
    src: __m256i,
    k: __mmask8,
    a: __m256i,
    const IMM8: i32,
) -> __m256i;
```

```rust
/// Rotate the bits in each packed 32-bit integer in a to the left by the number of bits specified in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_rol_epi32&expand=4681)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_rol_epi32(k: __mmask8, a: __m256i, const IMM8: i32) -> __m256i;

/// Rotate the bits in each packed 32-bit integer in a to the left by the number of bits specified in imm8, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_rol_epi32&expand=4679)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_rol_epi32(a: __m128i, const IMM8: i32) -> __m128i;

/// Rotate the bits in each packed 32-bit integer in a to the left by the number of bits specified in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_rol_epi32&expand=4677)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_mask_rol_epi32(
    src: __m128i,
    k: __mmask8,
    a: __m128i,
    const IMM8: i32,
) -> __m128i;

/// Rotate the bits in each packed 32-bit integer in a to the left by the number of bits specified in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_rol_epi32&expand=4678)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_maskz_rol_epi32(k: __mmask8, a: __m128i, const IMM8: i32) -> __m128i;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L19605).
