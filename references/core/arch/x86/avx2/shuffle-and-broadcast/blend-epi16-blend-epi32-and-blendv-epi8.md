# AVX2: blending integers with `_mm256_blend_epi16`, `_mm256_blend_epi32`, `_mm_blend_epi32` and `_mm256_blendv_epi8`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `blend_epi16`

```rust
/// Blends packed 16-bit integers from `a` and `b` using control mask `IMM8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_blend_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm256_blend_epi16(a: __m256i, b: __m256i, const IMM8: i32) -> __m256i;
```

## `blend_epi32`

```rust
/// Blends packed 32-bit integers from `a` and `b` using control mask `IMM4`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_blend_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm_blend_epi32(a: __m128i, b: __m128i, const IMM4: i32) -> __m128i;

/// Blends packed 32-bit integers from `a` and `b` using control mask `IMM8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_blend_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm256_blend_epi32(a: __m256i, b: __m256i, const IMM8: i32) -> __m256i;
```

## `blendv_epi8`

```rust
/// Blends packed 8-bit integers from `a` and `b` using `mask`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_blendv_epi8)
#[target_feature(enable = "avx2")]
pub fn _mm256_blendv_epi8(a: __m256i, b: __m256i, mask: __m256i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L389).
