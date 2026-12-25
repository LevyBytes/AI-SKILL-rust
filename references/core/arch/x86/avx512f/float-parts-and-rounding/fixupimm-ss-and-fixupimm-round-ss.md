# AVX-512F: fixing up the lowest single-precision float with `fixupimm_ss` and `fixupimm_round_ss`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `fixupimm_ss`

```rust
/// Fix up the lower single-precision (32-bit) floating-point elements in a and b using the lower 32-bit integer in c, store the result in the lower element of dst, and copy the upper 3 packed elements from b to the upper elements of dst. imm8 is used to set the required flags reporting.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=mm_fixupimm_ss&expand=2517)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_fixupimm_ss(a: __m128, b: __m128, c: __m128i, const IMM8: i32) -> __m128;

/// Fix up the lower single-precision (32-bit) floating-point elements in a and b using the lower 32-bit integer in c, store the result in the lower element of dst using writemask k (the element is copied from a when mask bit 0 is not set), and copy the upper 3 packed elements from b to the upper elements of dst. imm8 is used to set the required flags reporting.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=mm_mask_fixupimm_ss&expand=2518)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_mask_fixupimm_ss(
    a: __m128,
    k: __mmask8,
    b: __m128,
    c: __m128i,
    const IMM8: i32,
) -> __m128;

/// Fix up the lower single-precision (32-bit) floating-point elements in a and b using the lower 32-bit integer in c, store the result in the lower element of dst using zeromask k (the element is zeroed out when mask bit 0 is not set), and copy the upper 3 packed elements from b to the upper elements of dst. imm8 is used to set the required flags reporting.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=mm_maskz_fixupimm_ss&expand=2519)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_maskz_fixupimm_ss(
    k: __mmask8,
    a: __m128,
    b: __m128,
    c: __m128i,
    const IMM8: i32,
) -> __m128;
```

## `fixupimm_round_ss`

```rust
/// Fix up the lower single-precision (32-bit) floating-point elements in a and b using the lower 32-bit integer in c, store the result in the lower element of dst, and copy the upper 3 packed elements from b to the upper elements of dst. imm8 is used to set the required flags reporting.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=mm_fixupimm_round_ss&expand=2511)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_fixupimm_round_ss(
    a: __m128,
    b: __m128,
    c: __m128i,
    const IMM8: i32,
    const SAE: i32,
) -> __m128;

/// Fix up the lower single-precision (32-bit) floating-point elements in a and b using the lower 32-bit integer in c, store the result in the lower element of dst using writemask k (the element is copied from a when mask bit 0 is not set), and copy the upper 3 packed elements from b to the upper elements of dst. imm8 is used to set the required flags reporting.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=mm_mask_fixupimm_round_ss&expand=2512)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_mask_fixupimm_round_ss(
    a: __m128,
    k: __mmask8,
    b: __m128,
    c: __m128i,
    const IMM8: i32,
    const SAE: i32,
) -> __m128;
```

```rust
/// Fix up the lower single-precision (32-bit) floating-point elements in a and b using the lower 32-bit integer in c, store the result in the lower element of dst using zeromask k (the element is zeroed out when mask bit 0 is not set), and copy the upper 3 packed elements from b to the upper elements of dst. imm8 is used to set the required flags reporting.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=mm_maskz_fixupimm_round_ss&expand=2513)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_maskz_fixupimm_round_ss(
    k: __mmask8,
    a: __m128,
    b: __m128,
    c: __m128i,
    const IMM8: i32,
    const SAE: i32,
) -> __m128;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L42616).
