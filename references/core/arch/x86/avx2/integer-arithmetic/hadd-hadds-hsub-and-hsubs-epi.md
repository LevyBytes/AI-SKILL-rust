# AVX2: horizontal integer arithmetic with `_mm256_hadd_epi16`, `_mm256_hadd_epi32`, `_mm256_hadds_epi16`, `_mm256_hsub_epi16`, `_mm256_hsub_epi32` and `_mm256_hsubs_epi16`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `hadd_epi16`

```rust
/// Horizontally adds adjacent pairs of 16-bit integers in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_hadd_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm256_hadd_epi16(a: __m256i, b: __m256i) -> __m256i;
```

## `hadd_epi32`

```rust
/// Horizontally adds adjacent pairs of 32-bit integers in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_hadd_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm256_hadd_epi32(a: __m256i, b: __m256i) -> __m256i;
```

## `hadds_epi16`

```rust
/// Horizontally adds adjacent pairs of 16-bit integers in `a` and `b`
/// using saturation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_hadds_epi16)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_hadds_epi16(a: __m256i, b: __m256i) -> __m256i;
```

## `hsub_epi16`

```rust
/// Horizontally subtract adjacent pairs of 16-bit integers in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_hsub_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm256_hsub_epi16(a: __m256i, b: __m256i) -> __m256i;
```

## `hsub_epi32`

```rust
/// Horizontally subtract adjacent pairs of 32-bit integers in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_hsub_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm256_hsub_epi32(a: __m256i, b: __m256i) -> __m256i;
```

## `hsubs_epi16`

```rust
/// Horizontally subtract adjacent pairs of 16-bit integers in `a` and `b`
/// using saturation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_hsubs_epi16)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_hsubs_epi16(a: __m256i, b: __m256i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L949).
