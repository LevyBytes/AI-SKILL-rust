# AVX-512BW: `reduce_max_epi16` and `reduce_max_epu16`, largest element

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `reduce_max_epi16`

```rust
/// Reduce the packed 16-bit integers in a by maximum. Returns the maximum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_reduce_max_epi16)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_reduce_max_epi16(a: __m256i) -> i16;

/// Reduce the packed 16-bit integers in a by maximum using mask k. Returns the maximum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_reduce_max_epi16)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_mask_reduce_max_epi16(k: __mmask16, a: __m256i) -> i16;

/// Reduce the packed 16-bit integers in a by maximum. Returns the maximum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_reduce_max_epi16)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_reduce_max_epi16(a: __m128i) -> i16;

/// Reduce the packed 16-bit integers in a by maximum using mask k. Returns the maximum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_reduce_max_epi16)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_mask_reduce_max_epi16(k: __mmask8, a: __m128i) -> i16;
```

## `reduce_max_epu16`

```rust
/// Reduce the packed unsigned 16-bit integers in a by maximum. Returns the maximum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_reduce_max_epu16)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_reduce_max_epu16(a: __m256i) -> u16;

/// Reduce the packed unsigned 16-bit integers in a by maximum using mask k. Returns the maximum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_reduce_max_epu16)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_mask_reduce_max_epu16(k: __mmask16, a: __m256i) -> u16;

/// Reduce the packed unsigned 16-bit integers in a by maximum. Returns the maximum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_reduce_max_epu16)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_reduce_max_epu16(a: __m128i) -> u16;

/// Reduce the packed unsigned 16-bit integers in a by maximum using mask k. Returns the maximum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_reduce_max_epu16)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_mask_reduce_max_epu16(k: __mmask8, a: __m128i) -> u16;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L5370).
