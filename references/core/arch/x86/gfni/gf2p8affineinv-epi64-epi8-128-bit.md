# GFNI: affine transformation of the inverse on 128-bit vectors with `_mm_gf2p8affineinv_epi64_epi8`, `_mm_maskz_gf2p8affineinv_epi64_epi8` and `_mm_mask_gf2p8affineinv_epi64_epi8`

GFNI intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0.

## `gf2p8affineinv_epi64_epi8`

```rust
/// Performs an affine transformation on the inverted packed bytes in x.
/// That is computes a*inv(x)+b over the Galois Field 2^8 for each packed byte with a being a 8x8 bit matrix
/// and b being a constant 8-bit immediate value.
/// The inverse of a byte is defined with respect to the reduction polynomial x^8+x^4+x^3+x+1.
/// The inverse of 0 is 0.
/// Each pack of 8 bytes in x is paired with the 64-bit word at the same position in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_gf2p8affineinv_epi64_epi8)
#[target_feature(enable = "gfni")]
pub fn _mm_gf2p8affineinv_epi64_epi8(x: __m128i, a: __m128i, const B: i32) -> __m128i;

/// Performs an affine transformation on the inverted packed bytes in x.
/// That is computes a*inv(x)+b over the Galois Field 2^8 for each packed byte with a being a 8x8 bit matrix
/// and b being a constant 8-bit immediate value.
/// The inverse of a byte is defined with respect to the reduction polynomial x^8+x^4+x^3+x+1.
/// The inverse of 0 is 0.
/// Each pack of 8 bytes in x is paired with the 64-bit word at the same position in a.
///
/// Uses the writemask in k - elements are zeroed in the result if the corresponding mask bit is not set.
/// Otherwise the computation result is written into the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_gf2p8affineinv_epi64_epi8)
#[target_feature(enable = "gfni,avx512bw,avx512vl")]
pub fn _mm_maskz_gf2p8affineinv_epi64_epi8(
    k: __mmask16,
    x: __m128i,
    a: __m128i,
    const B: i32,
) -> __m128i;
```

```rust
/// Performs an affine transformation on the inverted packed bytes in x.
/// That is computes a*inv(x)+b over the Galois Field 2^8 for each packed byte with a being a 8x8 bit matrix
/// and b being a constant 8-bit immediate value.
/// The inverse of a byte is defined with respect to the reduction polynomial x^8+x^4+x^3+x+1.
/// The inverse of 0 is 0.
/// Each pack of 8 bytes in x is paired with the 64-bit word at the same position in a.
///
/// Uses the writemask in k - elements are copied from src if the corresponding mask bit is not set.
/// Otherwise the computation result is written into the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_gf2p8affineinv_epi64_epi8)
#[target_feature(enable = "gfni,avx512bw,avx512vl")]
pub fn _mm_mask_gf2p8affineinv_epi64_epi8(
    src: __m128i,
    k: __mmask16,
    x: __m128i,
    a: __m128i,
    const B: i32,
) -> __m128i;
```

Source: [`gfni.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/gfni.rs#L665).
