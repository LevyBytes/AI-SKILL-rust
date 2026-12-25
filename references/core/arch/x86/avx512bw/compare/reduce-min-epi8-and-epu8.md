# AVX-512BW: `reduce_min_epi8` and `reduce_min_epu8`, smallest element

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `reduce_min_epi8`

```rust
/// Reduce the packed 8-bit integers in a by minimum. Returns the minimum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_reduce_min_epi8)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_reduce_min_epi8(a: __m256i) -> i8;

/// Reduce the packed 8-bit integers in a by minimum using mask k. Returns the minimum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_reduce_min_epi8)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_mask_reduce_min_epi8(k: __mmask32, a: __m256i) -> i8;

/// Reduce the packed 8-bit integers in a by minimum. Returns the minimum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_reduce_min_epi8)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_reduce_min_epi8(a: __m128i) -> i8;

/// Reduce the packed 8-bit integers in a by minimum using mask k. Returns the minimum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_reduce_min_epi8)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_mask_reduce_min_epi8(k: __mmask16, a: __m128i) -> i8;
```

## `reduce_min_epu8`

```rust
/// Reduce the packed unsigned 8-bit integers in a by minimum. Returns the minimum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_reduce_min_epu8)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_reduce_min_epu8(a: __m256i) -> u8;

/// Reduce the packed unsigned 8-bit integers in a by minimum using mask k. Returns the minimum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_reduce_min_epu8)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_mask_reduce_min_epu8(k: __mmask32, a: __m256i) -> u8;

/// Reduce the packed unsigned 8-bit integers in a by minimum. Returns the minimum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_reduce_min_epu8)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_reduce_min_epu8(a: __m128i) -> u8;

/// Reduce the packed unsigned 8-bit integers in a by minimum using mask k. Returns the minimum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_reduce_min_epu8)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_mask_reduce_min_epu8(k: __mmask16, a: __m128i) -> u8;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L5590).
