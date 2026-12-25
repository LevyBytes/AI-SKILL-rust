# AVX-512 VBMI: `permutex2var_epi8`, bytes of two vectors by index, 128-bit vectors

AVX-512 VBMI intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0.

## `permutex2var_epi8`

```rust
/// Shuffle 8-bit integers in a and b across lanes using the corresponding selector and index in idx, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_permutex2var_epi8&expand=4254)
#[target_feature(enable = "avx512vbmi,avx512vl")]
pub fn _mm_permutex2var_epi8(a: __m128i, idx: __m128i, b: __m128i) -> __m128i;

/// Shuffle 8-bit integers in a and b across lanes using the corresponding selector and index in idx, and store the results in dst using writemask k (elements are copied from a when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_permutex2var_epi8&expand=4251)
#[target_feature(enable = "avx512vbmi,avx512vl")]
pub fn _mm_mask_permutex2var_epi8(
    a: __m128i,
    k: __mmask16,
    idx: __m128i,
    b: __m128i,
) -> __m128i;

/// Shuffle 8-bit integers in a and b across lanes using the corresponding selector and index in idx, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_permutex2var_epi8&expand=4253)
#[target_feature(enable = "avx512vbmi,avx512vl")]
pub fn _mm_maskz_permutex2var_epi8(
    k: __mmask16,
    a: __m128i,
    idx: __m128i,
    b: __m128i,
) -> __m128i;

/// Shuffle 8-bit integers in a and b across lanes using the corresponding selector and index in idx, and store the results in dst using writemask k (elements are copied from a when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask2_permutex2var_epi8&expand=4252)
#[target_feature(enable = "avx512vbmi,avx512vl")]
pub fn _mm_mask2_permutex2var_epi8(
    a: __m128i,
    idx: __m128i,
    k: __mmask16,
    b: __m128i,
) -> __m128i;
```

Source: [`avx512vbmi.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512vbmi.rs#L150).
