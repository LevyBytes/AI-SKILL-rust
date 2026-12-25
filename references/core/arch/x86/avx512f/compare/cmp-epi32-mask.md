# AVX-512F: comparing packed signed 32-bit integers by a chosen predicate with `cmp_epi32_mask`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cmp_epi32_mask`

```rust
/// Compare packed signed 32-bit integers in a and b based on the comparison operand specified by imm8, and store the results in mask vector k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_cmp_epi32_mask&expand=697)
#[target_feature(enable = "avx512f")]
pub fn _mm512_cmp_epi32_mask(
    a: __m512i,
    b: __m512i,
    const IMM3: _MM_CMPINT_ENUM,
) -> __mmask16;

/// Compare packed signed 32-bit integers in a and b based on the comparison operand specified by imm8, and store the results in mask vector k using zeromask k1 (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_cmp_epi32_mask&expand=698)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_cmp_epi32_mask(
    k1: __mmask16,
    a: __m512i,
    b: __m512i,
    const IMM3: _MM_CMPINT_ENUM,
) -> __mmask16;

/// Compare packed signed 32-bit integers in a and b based on the comparison operand specified by imm8, and store the results in mask vector k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=#text=_mm256_cmp_epi32_mask&expand=695)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_cmp_epi32_mask(
    a: __m256i,
    b: __m256i,
    const IMM3: _MM_CMPINT_ENUM,
) -> __mmask8;
```

```rust
/// Compare packed signed 32-bit integers in a and b based on the comparison operand specified by imm8, and store the results in mask vector k using zeromask k1 (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_cmp_epi32_mask&expand=696)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_cmp_epi32_mask(
    k1: __mmask8,
    a: __m256i,
    b: __m256i,
    const IMM3: _MM_CMPINT_ENUM,
) -> __mmask8;

/// Compare packed signed 32-bit integers in a and b based on the comparison operand specified by imm8, and store the results in mask vector k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmp_epi32_mask&expand=693)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_cmp_epi32_mask(a: __m128i, b: __m128i, const IMM3: _MM_CMPINT_ENUM) -> __mmask8;

/// Compare packed signed 32-bit integers in a and b based on the comparison operand specified by imm8, and store the results in mask vector k using zeromask k1 (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_cmp_epi32_mask&expand=694)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_mask_cmp_epi32_mask(
    k1: __mmask8,
    a: __m128i,
    b: __m128i,
    const IMM3: _MM_CMPINT_ENUM,
) -> __mmask8;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L33298).
