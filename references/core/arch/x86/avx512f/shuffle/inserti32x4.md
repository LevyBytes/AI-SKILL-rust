# AVX-512F: putting a 128-bit block of integers into a vector with `inserti32x4`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `inserti32x4`

```rust
/// Copy a to dst, then insert 128 bits (composed of 4 packed 32-bit integers) from b into dst at the location specified by imm8.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_inserti32x4&expand=3174)
#[target_feature(enable = "avx512f")]
pub fn _mm512_inserti32x4(a: __m512i, b: __m128i, const IMM8: i32) -> __m512i;

/// Copy a to tmp, then insert 128 bits (composed of 4 packed 32-bit integers) from b into tmp at the location specified by imm8. Store tmp to dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_inserti32x4&expand=3175)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_inserti32x4(
    src: __m512i,
    k: __mmask16,
    a: __m512i,
    b: __m128i,
    const IMM8: i32,
) -> __m512i;

/// Copy a to tmp, then insert 128 bits (composed of 4 packed 32-bit integers) from b into tmp at the location specified by imm8. Store tmp to dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_inserti32x4&expand=3176)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_inserti32x4(
    k: __mmask16,
    a: __m512i,
    b: __m128i,
    const IMM8: i32,
) -> __m512i;

/// Copy a to dst, then insert 128 bits (composed of 4 packed 32-bit integers) from b into dst at the location specified by imm8.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_inserti32x4&expand=3171)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_inserti32x4(a: __m256i, b: __m128i, const IMM8: i32) -> __m256i;
```

```rust
/// Copy a to tmp, then insert 128 bits (composed of 4 packed 32-bit integers) from b into tmp at the location specified by imm8. Store tmp to dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_inserti32x4&expand=3172)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_inserti32x4(
    src: __m256i,
    k: __mmask8,
    a: __m256i,
    b: __m128i,
    const IMM8: i32,
) -> __m256i;

/// Copy a to tmp, then insert 128 bits (composed of 4 packed 32-bit integers) from b into tmp at the location specified by imm8. Store tmp to dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_inserti32x4&expand=3173)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_inserti32x4(
    k: __mmask8,
    a: __m256i,
    b: __m128i,
    const IMM8: i32,
) -> __m256i;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L26383).
