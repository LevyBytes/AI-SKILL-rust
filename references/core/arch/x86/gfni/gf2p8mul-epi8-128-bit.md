# GFNI: GF(2^8) multiplication on 128-bit vectors with `_mm_gf2p8mul_epi8`, `_mm_mask_gf2p8mul_epi8` and `_mm_maskz_gf2p8mul_epi8`

GFNI intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0.

## `gf2p8mul_epi8`

```rust
/// Performs a multiplication in GF(2^8) on the packed bytes.
/// The field is in polynomial representation with the reduction polynomial
///  x^8 + x^4 + x^3 + x + 1.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_gf2p8mul_epi8)
#[target_feature(enable = "gfni")]
pub fn _mm_gf2p8mul_epi8(a: __m128i, b: __m128i) -> __m128i;

/// Performs a multiplication in GF(2^8) on the packed bytes.
/// The field is in polynomial representation with the reduction polynomial
///  x^8 + x^4 + x^3 + x + 1.
///
/// Uses the writemask in k - elements are copied from src if the corresponding mask bit is not set.
/// Otherwise the computation result is written into the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_gf2p8mul_epi8)
#[target_feature(enable = "gfni,avx512bw,avx512vl")]
pub fn _mm_mask_gf2p8mul_epi8(
    src: __m128i,
    k: __mmask16,
    a: __m128i,
    b: __m128i,
) -> __m128i;

/// Performs a multiplication in GF(2^8) on the packed bytes.
/// The field is in polynomial representation with the reduction polynomial
///  x^8 + x^4 + x^3 + x + 1.
///
/// Uses the writemask in k - elements are zeroed in the result if the corresponding mask bit is not set.
/// Otherwise the computation result is written into the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_gf2p8mul_epi8)
#[target_feature(enable = "gfni,avx512bw,avx512vl")]
pub fn _mm_maskz_gf2p8mul_epi8(k: __mmask16, a: __m128i, b: __m128i) -> __m128i;
```

Source: [`gfni.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/gfni.rs#L181).
