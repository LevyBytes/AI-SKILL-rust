# AVX-512F: putting a 128-bit block of floats into a vector with `insertf32x4`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `insertf32x4`

```rust
/// Copy a to dst, then insert 128 bits (composed of 4 packed single-precision (32-bit) floating-point elements) from b into dst at the location specified by imm8.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_insertf32x4&expand=3155)
#[target_feature(enable = "avx512f")]
pub fn _mm512_insertf32x4(a: __m512, b: __m128, const IMM8: i32) -> __m512;

/// Copy a to tmp, then insert 128 bits (composed of 4 packed single-precision (32-bit) floating-point elements) from b into tmp at the location specified by imm8. Store tmp to dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_insertf32x4&expand=3156)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_insertf32x4(
    src: __m512,
    k: __mmask16,
    a: __m512,
    b: __m128,
    const IMM8: i32,
) -> __m512;

/// Copy a to tmp, then insert 128 bits (composed of 4 packed single-precision (32-bit) floating-point elements) from b into tmp at the location specified by imm8. Store tmp to dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_insertf32x4&expand=3157)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_insertf32x4(
    k: __mmask16,
    a: __m512,
    b: __m128,
    const IMM8: i32,
) -> __m512;

/// Copy a to dst, then insert 128 bits (composed of 4 packed single-precision (32-bit) floating-point elements) from b into dst at the location specified by imm8.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_insertf32x4&expand=3152)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_insertf32x4(a: __m256, b: __m128, const IMM8: i32) -> __m256;
```

```rust
/// Copy a to tmp, then insert 128 bits (composed of 4 packed single-precision (32-bit) floating-point elements) from b into tmp at the location specified by imm8. Store tmp to dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_insertf32x4&expand=3153)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_insertf32x4(
    src: __m256,
    k: __mmask8,
    a: __m256,
    b: __m128,
    const IMM8: i32,
) -> __m256;

/// Copy a to tmp, then insert 128 bits (composed of 4 packed single-precision (32-bit) floating-point elements) from b into tmp at the location specified by imm8. Store tmp to dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_insertf32x4&expand=3154)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_insertf32x4(
    k: __mmask8,
    a: __m256,
    b: __m128,
    const IMM8: i32,
) -> __m256;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L26601).
