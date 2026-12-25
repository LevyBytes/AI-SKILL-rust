# AVX2: smaller of two integers with `_mm256_min_epi8`, `_mm256_min_epi16`, `_mm256_min_epi32`, `_mm256_min_epu8`, `_mm256_min_epu16` and `_mm256_min_epu32`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `min_epi8`

```rust
/// Compares packed 8-bit integers in `a` and `b`, and returns the packed
/// minimum values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_min_epi8)
#[target_feature(enable = "avx2")]
pub fn _mm256_min_epi8(a: __m256i, b: __m256i) -> __m256i;
```

## `min_epi16`

```rust
/// Compares packed 16-bit integers in `a` and `b`, and returns the packed
/// minimum values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_min_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm256_min_epi16(a: __m256i, b: __m256i) -> __m256i;
```

## `min_epi32`

```rust
/// Compares packed 32-bit integers in `a` and `b`, and returns the packed
/// minimum values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_min_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm256_min_epi32(a: __m256i, b: __m256i) -> __m256i;
```

## `min_epu8`

```rust
/// Compares packed unsigned 8-bit integers in `a` and `b`, and returns
/// the packed minimum values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_min_epu8)
#[target_feature(enable = "avx2")]
pub fn _mm256_min_epu8(a: __m256i, b: __m256i) -> __m256i;
```

## `min_epu16`

```rust
/// Compares packed unsigned 16-bit integers in `a` and `b`, and returns
/// the packed minimum values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_min_epu16)
#[target_feature(enable = "avx2")]
pub fn _mm256_min_epu16(a: __m256i, b: __m256i) -> __m256i;
```

## `min_epu32`

```rust
/// Compares packed unsigned 32-bit integers in `a` and `b`, and returns
/// the packed minimum values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_min_epu32)
#[target_feature(enable = "avx2")]
pub fn _mm256_min_epu32(a: __m256i, b: __m256i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L2107).
