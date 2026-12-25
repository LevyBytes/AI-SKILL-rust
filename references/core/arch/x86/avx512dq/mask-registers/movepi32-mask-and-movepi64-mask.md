# AVX-512DQ: `movepi32_mask` and `movepi64_mask`, sign bits to a mask

AVX-512DQ intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `movepi32_mask`

```rust
/// Set each bit of mask register k based on the most significant bit of the corresponding packed 32-bit
/// integer in a.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_movepi32_mask&ig_expand=4612)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq,avx512vl")]
pub fn _mm_movepi32_mask(a: __m128i) -> __mmask8;

/// Set each bit of mask register k based on the most significant bit of the corresponding packed 32-bit
/// integer in a.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_movepi32_mask&ig_expand=4613)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq,avx512vl")]
pub fn _mm256_movepi32_mask(a: __m256i) -> __mmask8;

/// Set each bit of mask register k based on the most significant bit of the corresponding packed 32-bit
/// integer in a.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_movepi32_mask&ig_expand=4614)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq")]
pub fn _mm512_movepi32_mask(a: __m512i) -> __mmask16;
```

## `movepi64_mask`

```rust
/// Set each bit of mask register k based on the most significant bit of the corresponding packed 64-bit
/// integer in a.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_movepi64_mask&ig_expand=4615)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq,avx512vl")]
pub fn _mm_movepi64_mask(a: __m128i) -> __mmask8;

/// Set each bit of mask register k based on the most significant bit of the corresponding packed 64-bit
/// integer in a.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_movepi64_mask&ig_expand=4616)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq,avx512vl")]
pub fn _mm256_movepi64_mask(a: __m256i) -> __mmask8;

/// Set each bit of mask register k based on the most significant bit of the corresponding packed 64-bit
/// integer in a.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_movepi64_mask&ig_expand=4617)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq")]
pub fn _mm512_movepi64_mask(a: __m512i) -> __mmask8;
```

Source: [`avx512dq.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512dq.rs#L4902).
