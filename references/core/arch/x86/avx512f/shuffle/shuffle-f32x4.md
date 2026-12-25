# AVX-512F: rearranging whole 128-bit blocks of single-precision floats from two vectors with `shuffle_f32x4`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `shuffle_f32x4`

```rust
/// Shuffle 128-bits (composed of 4 single-precision (32-bit) floating-point elements) selected by imm8 from a and b, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_shuffle_f32x4&expand=5165)
#[target_feature(enable = "avx512f")]
pub fn _mm512_shuffle_f32x4(a: __m512, b: __m512, const MASK: i32) -> __m512;

/// Shuffle 128-bits (composed of 4 single-precision (32-bit) floating-point elements) selected by imm8 from a and b, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_shuffle_f32x4&expand=5163)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_shuffle_f32x4(
    src: __m512,
    k: __mmask16,
    a: __m512,
    b: __m512,
    const MASK: i32,
) -> __m512;

/// Shuffle 128-bits (composed of 4 single-precision (32-bit) floating-point elements) selected by imm8 from a and b, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_shuffle_f32x4&expand=5164)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_shuffle_f32x4(
    k: __mmask16,
    a: __m512,
    b: __m512,
    const MASK: i32,
) -> __m512;

/// Shuffle 128-bits (composed of 4 single-precision (32-bit) floating-point elements) selected by imm8 from a and b, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_shuffle_f32x4&expand=5162)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_shuffle_f32x4(a: __m256, b: __m256, const MASK: i32) -> __m256;
```

```rust
/// Shuffle 128-bits (composed of 4 single-precision (32-bit) floating-point elements) selected by imm8 from a and b, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_shuffle_f32x4&expand=5160)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_shuffle_f32x4(
    src: __m256,
    k: __mmask8,
    a: __m256,
    b: __m256,
    const MASK: i32,
) -> __m256;

/// Shuffle 128-bits (composed of 4 single-precision (32-bit) floating-point elements) selected by imm8 from a and b, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_shuffle_f32x4&expand=5161)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_shuffle_f32x4(
    k: __mmask8,
    a: __m256,
    b: __m256,
    const MASK: i32,
) -> __m256;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L25396).
