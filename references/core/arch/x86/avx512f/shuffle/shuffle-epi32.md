# AVX-512F: rearranging 32-bit integers within 128-bit lanes with `shuffle_epi32`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `shuffle_epi32`

```rust
/// Shuffle single-precision (32-bit) floating-point elements in a within 128-bit lanes using the control in imm8, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_shuffle_epi32&expand=5150)
#[target_feature(enable = "avx512f")]
pub fn _mm512_shuffle_epi32(a: __m512i, const MASK: _MM_PERM_ENUM) -> __m512i;

/// Shuffle 32-bit integers in a within 128-bit lanes using the control in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_shuffle_epi32&expand=5148)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_shuffle_epi32(
    src: __m512i,
    k: __mmask16,
    a: __m512i,
    const MASK: _MM_PERM_ENUM,
) -> __m512i;

/// Shuffle 32-bit integers in a within 128-bit lanes using the control in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_shuffle_epi32&expand=5149)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_shuffle_epi32(
    k: __mmask16,
    a: __m512i,
    const MASK: _MM_PERM_ENUM,
) -> __m512i;

/// Shuffle 32-bit integers in a within 128-bit lanes using the control in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_shuffle_epi32&expand=5145)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_shuffle_epi32(
    src: __m256i,
    k: __mmask8,
    a: __m256i,
    const MASK: _MM_PERM_ENUM,
) -> __m256i;
```

```rust
/// Shuffle 32-bit integers in a within 128-bit lanes using the control in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_shuffle_epi32&expand=5146)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_shuffle_epi32(
    k: __mmask8,
    a: __m256i,
    const MASK: _MM_PERM_ENUM,
) -> __m256i;

/// Shuffle 32-bit integers in a within 128-bit lanes using the control in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_shuffle_epi32&expand=5142)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_mask_shuffle_epi32(
    src: __m128i,
    k: __mmask8,
    a: __m128i,
    const MASK: _MM_PERM_ENUM,
) -> __m128i;

/// Shuffle 32-bit integers in a within 128-bit lanes using the control in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_shuffle_epi32&expand=5143)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_maskz_shuffle_epi32(
    k: __mmask8,
    a: __m128i,
    const MASK: _MM_PERM_ENUM,
) -> __m128i;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L24619).
