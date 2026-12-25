# AVX-512BW: `movepi8_mask` and `movepi16_mask`, sign bits to a mask

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `movepi8_mask`

```rust
/// Set each bit of mask register k based on the most significant bit of the corresponding packed 8-bit integer in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_movepi8_mask&expand=3883)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_movepi8_mask(a: __m512i) -> __mmask64;

/// Set each bit of mask register k based on the most significant bit of the corresponding packed 8-bit integer in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_movepi8_mask&expand=3882)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_movepi8_mask(a: __m256i) -> __mmask32;

/// Set each bit of mask register k based on the most significant bit of the corresponding packed 8-bit integer in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_movepi8_mask&expand=3881)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_movepi8_mask(a: __m128i) -> __mmask16;
```

## `movepi16_mask`

```rust
/// Set each bit of mask register k based on the most significant bit of the corresponding packed 16-bit integer in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_movepi16_mask&expand=3873)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_movepi16_mask(a: __m512i) -> __mmask32;

/// Set each bit of mask register k based on the most significant bit of the corresponding packed 16-bit integer in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_movepi16_mask&expand=3872)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_movepi16_mask(a: __m256i) -> __mmask16;

/// Set each bit of mask register k based on the most significant bit of the corresponding packed 16-bit integer in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_movepi16_mask&expand=3871)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_movepi16_mask(a: __m128i) -> __mmask8;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L10750).
