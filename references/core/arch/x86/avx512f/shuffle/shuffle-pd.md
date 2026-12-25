# AVX-512F: combining double-precision floats of two vectors within 128-bit lanes with `shuffle_pd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `shuffle_pd`

```rust
/// Shuffle double-precision (64-bit) floating-point elements within 128-bit lanes using the control in imm8, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_shuffle_pd&expand=5192)
#[target_feature(enable = "avx512f")]
pub fn _mm512_shuffle_pd(a: __m512d, b: __m512d, const MASK: i32) -> __m512d;

/// Shuffle double-precision (64-bit) floating-point elements within 128-bit lanes using the control in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_shuffle_pd&expand=5190)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_shuffle_pd(
    src: __m512d,
    k: __mmask8,
    a: __m512d,
    b: __m512d,
    const MASK: i32,
) -> __m512d;

/// Shuffle double-precision (64-bit) floating-point elements within 128-bit lanes using the control in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_shuffle_pd&expand=5191)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_shuffle_pd(
    k: __mmask8,
    a: __m512d,
    b: __m512d,
    const MASK: i32,
) -> __m512d;

/// Shuffle double-precision (64-bit) floating-point elements within 128-bit lanes using the control in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_shuffle_pd&expand=5187)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_shuffle_pd(
    src: __m256d,
    k: __mmask8,
    a: __m256d,
    b: __m256d,
    const MASK: i32,
) -> __m256d;
```

```rust
/// Shuffle double-precision (64-bit) floating-point elements within 128-bit lanes using the control in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_shuffle_pd&expand=5188)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_shuffle_pd(
    k: __mmask8,
    a: __m256d,
    b: __m256d,
    const MASK: i32,
) -> __m256d;

/// Shuffle double-precision (64-bit) floating-point elements within 128-bit lanes using the control in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_shuffle_pd&expand=5184)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_mask_shuffle_pd(
    src: __m128d,
    k: __mmask8,
    a: __m128d,
    b: __m128d,
    const MASK: i32,
) -> __m128d;

/// Shuffle double-precision (64-bit) floating-point elements within 128-bit lanes using the control in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_shuffle_pd&expand=5185)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_maskz_shuffle_pd(
    k: __mmask8,
    a: __m128d,
    b: __m128d,
    const MASK: i32,
) -> __m128d;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L24938).
