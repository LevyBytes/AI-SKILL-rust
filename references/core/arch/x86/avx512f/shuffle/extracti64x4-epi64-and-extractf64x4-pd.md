# AVX-512F: taking a 256-bit half out of a vector with `extracti64x4_epi64` and `extractf64x4_pd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `extracti64x4_epi64`

```rust
/// Extract 256 bits (composed of 4 packed 64-bit integers) from a, selected with IMM1, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_extracti64x4_epi64&expand=2473)
#[target_feature(enable = "avx512f")]
pub fn _mm512_extracti64x4_epi64(a: __m512i, const IMM1: i32) -> __m256i;

/// Extract 256 bits (composed of 4 packed 64-bit integers) from a, selected with IMM1, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_extracti64x4_epi64&expand=2474)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_extracti64x4_epi64(
    src: __m256i,
    k: __mmask8,
    a: __m512i,
    const IMM1: i32,
) -> __m256i;

/// Extract 256 bits (composed of 4 packed 64-bit integers) from a, selected with IMM1, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_extracti64x4_epi64&expand=2475)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_extracti64x4_epi64(
    k: __mmask8,
    a: __m512i,
    const IMM1: i32,
) -> __m256i;
```

## `extractf64x4_pd`

```rust
/// Extract 256 bits (composed of 4 packed double-precision (64-bit) floating-point elements) from a, selected with imm8, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_extractf64x4_pd&expand=2454)
#[target_feature(enable = "avx512f")]
pub fn _mm512_extractf64x4_pd(a: __m512d, const IMM8: i32) -> __m256d;

/// Extract 256 bits (composed of 4 packed double-precision (64-bit) floating-point elements) from a, selected with imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_extractf64x4_pd&expand=2455)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_extractf64x4_pd(
    src: __m256d,
    k: __mmask8,
    a: __m512d,
    const IMM8: i32,
) -> __m256d;

/// Extract 256 bits (composed of 4 packed double-precision (64-bit) floating-point elements) from a, selected with imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_extractf64x4_pd&expand=2456)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_extractf64x4_pd(k: __mmask8, a: __m512d, const IMM8: i32) -> __m256d;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L25822).
