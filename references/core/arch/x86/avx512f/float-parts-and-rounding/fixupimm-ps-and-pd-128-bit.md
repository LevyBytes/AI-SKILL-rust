# AVX-512F: fixing up packed floats in 128-bit vectors with `_mm_fixupimm_ps` and `_mm_fixupimm_pd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `fixupimm_ps`

```rust
/// Fix up packed single-precision (32-bit) floating-point elements in a and b using packed 32-bit integers in c, and store the results in dst. imm8 is used to set the required flags reporting.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_fixupimm_ps&expand=2493)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_fixupimm_ps(a: __m128, b: __m128, c: __m128i, const IMM8: i32) -> __m128;

/// Fix up packed single-precision (32-bit) floating-point elements in a and b using packed 32-bit integers in c, and store the results in dst using writemask k (elements are copied from a when the corresponding mask bit is not set). imm8 is used to set the required flags reporting.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_fixupimm_ps&expand=2494)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_mask_fixupimm_ps(
    a: __m128,
    k: __mmask8,
    b: __m128,
    c: __m128i,
    const IMM8: i32,
) -> __m128;

/// Fix up packed single-precision (32-bit) floating-point elements in a and b using packed 32-bit integers in c, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set). imm8 is used to set the required flags reporting.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_fixupimm_ps&expand=2495)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_maskz_fixupimm_ps(
    k: __mmask8,
    a: __m128,
    b: __m128,
    c: __m128i,
    const IMM8: i32,
) -> __m128;
```

## `fixupimm_pd`

```rust
/// Fix up packed double-precision (64-bit) floating-point elements in a and b using packed 64-bit integers in c, and store the results in dst. imm8 is used to set the required flags reporting.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_fixupimm_pd&expand=2484)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_fixupimm_pd(a: __m128d, b: __m128d, c: __m128i, const IMM8: i32) -> __m128d;

/// Fix up packed double-precision (64-bit) floating-point elements in a and b using packed 64-bit integers in c, and store the results in dst using writemask k (elements are copied from a when the corresponding mask bit is not set). imm8 is used to set the required flags reporting.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_fixupimm_pd&expand=2485)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_mask_fixupimm_pd(
    a: __m128d,
    k: __mmask8,
    b: __m128d,
    c: __m128i,
    const IMM8: i32,
) -> __m128d;

/// Fix up packed double-precision (64-bit) floating-point elements in a and b using packed 64-bit integers in c, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set). imm8 is used to set the required flags reporting.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_fixupimm_pd&expand=2486)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_maskz_fixupimm_pd(
    k: __mmask8,
    a: __m128d,
    b: __m128d,
    c: __m128i,
    const IMM8: i32,
) -> __m128d;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L6655).
