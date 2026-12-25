# AVX2: multiply and add adjacent pairs with `_mm256_madd_epi16` and `_mm256_maddubs_epi16`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `madd_epi16`

```rust
/// Multiplies packed signed 16-bit integers in `a` and `b`, producing
/// intermediate signed 32-bit integers. Horizontally add adjacent pairs
/// of intermediate 32-bit integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_madd_epi16)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_madd_epi16(a: __m256i, b: __m256i) -> __m256i;
```

## `maddubs_epi16`

```rust
/// Vertically multiplies each unsigned 8-bit integer from `a` with the
/// corresponding signed 8-bit integer from `b`, producing intermediate
/// signed 16-bit integers. Horizontally add adjacent pairs of intermediate
/// signed 16-bit integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maddubs_epi16)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_maddubs_epi16(a: __m256i, b: __m256i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L1844).
