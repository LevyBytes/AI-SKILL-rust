# AVX-512F: rearranging double-precision floats within 128-bit lanes with `permute_pd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `permute_pd`

```rust
/// Shuffle double-precision (64-bit) floating-point elements in a within 128-bit lanes using the control in imm8, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_permute_pd&expand=4161)
#[target_feature(enable = "avx512f")]
pub fn _mm512_permute_pd(a: __m512d, const MASK: i32) -> __m512d;

/// Shuffle double-precision (64-bit) floating-point elements in a within 128-bit lanes using the control in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_permute_pd&expand=4159)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_permute_pd(
    src: __m512d,
    k: __mmask8,
    a: __m512d,
    const MASK: i32,
) -> __m512d;

/// Shuffle double-precision (64-bit) floating-point elements in a within 128-bit lanes using the control in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_permute_pd&expand=4160)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_permute_pd(k: __mmask8, a: __m512d, const MASK: i32) -> __m512d;

/// Shuffle double-precision (64-bit) floating-point elements in a within 128-bit lanes using the control in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_permute_pd&expand=4156)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_permute_pd(
    src: __m256d,
    k: __mmask8,
    a: __m256d,
    const MASK: i32,
) -> __m256d;

/// Shuffle double-precision (64-bit) floating-point elements in a within 128-bit lanes using the control in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_permute_pd&expand=4157)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_permute_pd(k: __mmask8, a: __m256d, const MASK: i32) -> __m256d;
```

```rust
/// Shuffle double-precision (64-bit) floating-point elements in a within 128-bit lanes using the control in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_permute_pd&expand=4153)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_mask_permute_pd(
    src: __m128d,
    k: __mmask8,
    a: __m128d,
    const IMM2: i32,
) -> __m128d;

/// Shuffle double-precision (64-bit) floating-point elements in a within 128-bit lanes using the control in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_permute_pd&expand=4154)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_maskz_permute_pd(k: __mmask8, a: __m128d, const IMM2: i32) -> __m128d;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L22964).
