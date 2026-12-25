# AVX2: repeating the lowest integer with `_mm256_broadcastb_epi8`, `_mm256_broadcastw_epi16`, `_mm256_broadcastd_epi32` and `_mm256_broadcastq_epi64`, and the 128-bit forms

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `broadcastb_epi8`

```rust
/// Broadcasts the low packed 8-bit integer from `a` to all elements of
/// the 128-bit returned value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_broadcastb_epi8)
#[target_feature(enable = "avx2")]
pub fn _mm_broadcastb_epi8(a: __m128i) -> __m128i;

/// Broadcasts the low packed 8-bit integer from `a` to all elements of
/// the 256-bit returned value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_broadcastb_epi8)
#[target_feature(enable = "avx2")]
pub fn _mm256_broadcastb_epi8(a: __m128i) -> __m256i;
```

## `broadcastw_epi16`

```rust
/// Broadcasts the low packed 16-bit integer from a to all elements of
/// the 128-bit returned value
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_broadcastw_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm_broadcastw_epi16(a: __m128i) -> __m128i;

/// Broadcasts the low packed 16-bit integer from a to all elements of
/// the 256-bit returned value
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_broadcastw_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm256_broadcastw_epi16(a: __m128i) -> __m256i;
```

## `broadcastd_epi32`

```rust
/// Broadcasts the low packed 32-bit integer from `a` to all elements of
/// the 128-bit returned value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_broadcastd_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm_broadcastd_epi32(a: __m128i) -> __m128i;

/// Broadcasts the low packed 32-bit integer from `a` to all elements of
/// the 256-bit returned value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_broadcastd_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm256_broadcastd_epi32(a: __m128i) -> __m256i;
```

## `broadcastq_epi64`

```rust
/// Broadcasts the low packed 64-bit integer from `a` to all elements of
/// the 128-bit returned value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_broadcastq_epi64)
#[target_feature(enable = "avx2")]
pub fn _mm_broadcastq_epi64(a: __m128i) -> __m128i;

/// Broadcasts the low packed 64-bit integer from `a` to all elements of
/// the 256-bit returned value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_broadcastq_epi64)
#[target_feature(enable = "avx2")]
pub fn _mm256_broadcastq_epi64(a: __m128i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L445).
