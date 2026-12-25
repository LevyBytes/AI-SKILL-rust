# AVX-512BW: `alignr_epi8`, bytes across two concatenated lanes

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `alignr_epi8`

```rust
/// Concatenate pairs of 16-byte blocks in a and b into a 32-byte temporary result, shift the result right by imm8 bytes, and store the low 16 bytes in dst.
/// Unlike [`_mm_alignr_epi8`], [`_mm256_alignr_epi8`] functions, where the entire input vectors are concatenated to the temporary result,
/// this concatenation happens in 4 steps, where each step builds 32-byte temporary result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_alignr_epi8&expand=263)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_alignr_epi8(a: __m512i, b: __m512i, const IMM8: i32) -> __m512i;

/// Concatenate pairs of 16-byte blocks in a and b into a 32-byte temporary result, shift the result right by imm8 bytes, and store the low 16 bytes in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_alignr_epi8&expand=264)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_mask_alignr_epi8(
    src: __m512i,
    k: __mmask64,
    a: __m512i,
    b: __m512i,
    const IMM8: i32,
) -> __m512i;

/// Concatenate pairs of 16-byte blocks in a and b into a 32-byte temporary result, shift the result right by imm8 bytes, and store the low 16 bytes in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_alignr_epi8&expand=265)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_maskz_alignr_epi8(
    k: __mmask64,
    a: __m512i,
    b: __m512i,
    const IMM8: i32,
) -> __m512i;
```

```rust
/// Concatenate pairs of 16-byte blocks in a and b into a 32-byte temporary result, shift the result right by imm8 bytes, and store the low 16 bytes in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_alignr_epi8&expand=261)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_mask_alignr_epi8(
    src: __m256i,
    k: __mmask32,
    a: __m256i,
    b: __m256i,
    const IMM8: i32,
) -> __m256i;

/// Concatenate pairs of 16-byte blocks in a and b into a 32-byte temporary result, shift the result right by imm8 bytes, and store the low 16 bytes in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_alignr_epi8&expand=262)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_maskz_alignr_epi8(
    k: __mmask32,
    a: __m256i,
    b: __m256i,
    const IMM8: i32,
) -> __m256i;

/// Concatenate pairs of 16-byte blocks in a and b into a 32-byte temporary result, shift the result right by imm8 bytes, and store the low 16 bytes in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_alignr_epi8&expand=258)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_mask_alignr_epi8(
    src: __m128i,
    k: __mmask16,
    a: __m128i,
    b: __m128i,
    const IMM8: i32,
) -> __m128i;
```

```rust
/// Concatenate pairs of 16-byte blocks in a and b into a 32-byte temporary result, shift the result right by imm8 bytes, and store the low 16 bytes in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_alignr_epi8&expand=259)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_maskz_alignr_epi8(
    k: __mmask16,
    a: __m128i,
    b: __m128i,
    const IMM8: i32,
) -> __m128i;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L12127).
