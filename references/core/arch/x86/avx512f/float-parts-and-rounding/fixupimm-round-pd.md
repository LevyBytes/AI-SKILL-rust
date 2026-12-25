# AVX-512F: fixing up packed double-precision floats with control over exceptions, `fixupimm_round_pd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `fixupimm_round_pd`

```rust
/// Fix up packed double-precision (64-bit) floating-point elements in a and b using packed 64-bit integers in c, and store the results in dst. imm8 is used to set the required flags reporting.\
///
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_fixupimm_round_pd&expand=2502)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_fixupimm_round_pd(
    a: __m512d,
    b: __m512d,
    c: __m512i,
    const IMM8: i32,
    const SAE: i32,
) -> __m512d;

/// Fix up packed double-precision (64-bit) floating-point elements in a and b using packed 64-bit integers in c, and store the results in dst using writemask k (elements are copied from a when the corresponding mask bit is not set). imm8 is used to set the required flags reporting.\
///
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_fixupimm_round_pd&expand=2503)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_fixupimm_round_pd(
    a: __m512d,
    k: __mmask8,
    b: __m512d,
    c: __m512i,
    const IMM8: i32,
    const SAE: i32,
) -> __m512d;
```

```rust
/// Fix up packed double-precision (64-bit) floating-point elements in a and b using packed 64-bit integers in c, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set). imm8 is used to set the required flags reporting.\
///
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_fixupimm_round_pd&expand=2504)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_fixupimm_round_pd(
    k: __mmask8,
    a: __m512d,
    b: __m512d,
    c: __m512i,
    const IMM8: i32,
    const SAE: i32,
) -> __m512d;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L10801).
