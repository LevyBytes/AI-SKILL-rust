# AVX-512F: combining single-precision floats of two vectors within 128-bit lanes with `shuffle_ps`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `shuffle_ps`

```rust
/// Shuffle single-precision (32-bit) floating-point elements in a within 128-bit lanes using the control in imm8, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_shuffle_ps&expand=5203)
#[target_feature(enable = "avx512f")]
pub fn _mm512_shuffle_ps(a: __m512, b: __m512, const MASK: i32) -> __m512;

/// Shuffle single-precision (32-bit) floating-point elements in a within 128-bit lanes using the control in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_shuffle_ps&expand=5201)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_shuffle_ps(
    src: __m512,
    k: __mmask16,
    a: __m512,
    b: __m512,
    const MASK: i32,
) -> __m512;

/// Shuffle single-precision (32-bit) floating-point elements in a within 128-bit lanes using the control in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_shuffle_ps&expand=5202)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_shuffle_ps(
    k: __mmask16,
    a: __m512,
    b: __m512,
    const MASK: i32,
) -> __m512;

/// Shuffle single-precision (32-bit) floating-point elements in a within 128-bit lanes using the control in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_shuffle_ps&expand=5198)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_shuffle_ps(
    src: __m256,
    k: __mmask8,
    a: __m256,
    b: __m256,
    const MASK: i32,
) -> __m256;
```

```rust
/// Shuffle single-precision (32-bit) floating-point elements in a within 128-bit lanes using the control in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_shuffle_ps&expand=5199)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_shuffle_ps(
    k: __mmask8,
    a: __m256,
    b: __m256,
    const MASK: i32,
) -> __m256;

/// Shuffle single-precision (32-bit) floating-point elements in a using the control in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_shuffle_ps&expand=5195)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_mask_shuffle_ps(
    src: __m128,
    k: __mmask8,
    a: __m128,
    b: __m128,
    const MASK: i32,
) -> __m128;

/// Shuffle single-precision (32-bit) floating-point elements in a using the control in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_shuffle_ps&expand=5196)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_maskz_shuffle_ps(k: __mmask8, a: __m128, b: __m128, const MASK: i32) -> __m128;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L24780).
