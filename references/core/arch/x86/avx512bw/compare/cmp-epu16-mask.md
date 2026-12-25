# AVX-512BW: `cmp_epu16_mask`, comparison chosen by a constant

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cmp_epu16_mask`

```rust
/// Compare packed unsigned 16-bit integers in a and b based on the comparison operand specified by `IMM8`, and store the results in mask vector k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_cmp_epu16_mask&expand=715)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_cmp_epu16_mask(a: __m512i, b: __m512i, const IMM8: i32) -> __mmask32;

/// Compare packed unsigned 16-bit integers in a and b based on the comparison operand specified by imm8, and store the results in mask vector k using zeromask k1 (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_cmp_epu16_mask&expand=716)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_mask_cmp_epu16_mask(
    k1: __mmask32,
    a: __m512i,
    b: __m512i,
    const IMM8: i32,
) -> __mmask32;

/// Compare packed unsigned 16-bit integers in a and b based on the comparison operand specified by imm8, and store the results in mask vector k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cmp_epu16_mask&expand=713)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_cmp_epu16_mask(a: __m256i, b: __m256i, const IMM8: i32) -> __mmask16;

/// Compare packed unsigned 16-bit integers in a and b based on the comparison operand specified by imm8, and store the results in mask vector k using zeromask k1 (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_cmp_epu16_mask&expand=714)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_mask_cmp_epu16_mask(
    k1: __mmask16,
    a: __m256i,
    b: __m256i,
    const IMM8: i32,
) -> __mmask16;

/// Compare packed unsigned 16-bit integers in a and b based on the comparison operand specified by imm8, and store the results in mask vector k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmp_epu16_mask&expand=711)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_cmp_epu16_mask(a: __m128i, b: __m128i, const IMM8: i32) -> __mmask8;
```

```rust
/// Compare packed unsigned 16-bit integers in a and b based on the comparison operand specified by imm8, and store the results in mask vector k using zeromask k1 (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_cmp_epu16_mask&expand=712)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_mask_cmp_epu16_mask(
    k1: __mmask8,
    a: __m128i,
    b: __m128i,
    const IMM8: i32,
) -> __mmask8;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L4440).
