# AVX2: narrowing with saturation, `_mm256_packs_epi16`, `_mm256_packs_epi32`, `_mm256_packus_epi16` and `_mm256_packus_epi32`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `packs_epi16`

```rust
/// Converts packed 16-bit integers from `a` and `b` to packed 8-bit integers
/// using signed saturation
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_packs_epi16)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_packs_epi16(a: __m256i, b: __m256i) -> __m256i;
```

## `packs_epi32`

```rust
/// Converts packed 32-bit integers from `a` and `b` to packed 16-bit integers
/// using signed saturation
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_packs_epi32)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_packs_epi32(a: __m256i, b: __m256i) -> __m256i;
```

## `packus_epi16`

```rust
/// Converts packed 16-bit integers from `a` and `b` to packed 8-bit integers
/// using unsigned saturation
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_packus_epi16)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_packus_epi16(a: __m256i, b: __m256i) -> __m256i;
```

## `packus_epi32`

```rust
/// Converts packed 32-bit integers from `a` and `b` to packed 16-bit integers
/// using unsigned saturation
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_packus_epi32)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_packus_epi32(a: __m256i, b: __m256i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L2326).
