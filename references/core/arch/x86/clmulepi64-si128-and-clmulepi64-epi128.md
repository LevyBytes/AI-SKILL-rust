# PCLMULQDQ and VPCLMULQDQ: carry-less multiplication with `_mm_clmulepi64_si128`, `_mm256_clmulepi64_epi128` and `_mm512_clmulepi64_epi128`

## `clmulepi64_si128`

```rust
/// Performs a carry-less multiplication of two 64-bit polynomials over the
/// finite field GF(2).
///
/// The immediate byte is used for determining which halves of `a` and `b`
/// should be used. Immediate bits other than 0 and 4 are ignored.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_clmulepi64_si128)
#[target_feature(enable = "pclmulqdq")]
pub fn _mm_clmulepi64_si128(a: __m128i, b: __m128i, const IMM8: i32) -> __m128i;
```

PCLMULQDQ intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0.

## `clmulepi64_epi128`

```rust
/// Performs a carry-less multiplication of two 64-bit polynomials over the
/// finite field GF(2) - in each of the 4 128-bit lanes.
///
/// The immediate byte is used for determining which halves of each lane `a` and `b`
/// should be used. Immediate bits other than 0 and 4 are ignored.
/// All lanes share immediate byte.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_clmulepi64_epi128)
#[target_feature(enable = "vpclmulqdq,avx512f")]
pub fn _mm512_clmulepi64_epi128(a: __m512i, b: __m512i, const IMM8: i32) -> __m512i;

/// Performs a carry-less multiplication of two 64-bit polynomials over the
/// finite field GF(2) - in each of the 2 128-bit lanes.
///
/// The immediate byte is used for determining which halves of each lane `a` and `b`
/// should be used. Immediate bits other than 0 and 4 are ignored.
/// All lanes share immediate byte.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_clmulepi64_epi128)
#[target_feature(enable = "vpclmulqdq")]
pub fn _mm256_clmulepi64_epi128(a: __m256i, b: __m256i, const IMM8: i32) -> __m256i;
```

VPCLMULQDQ intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0.

Source: [`pclmulqdq.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/pclmulqdq.rs#L31), [`vpclmulqdq.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/vpclmulqdq.rs).
