# AVX2: high half of 16-bit products with `_mm256_mulhi_epi16`, `_mm256_mulhi_epu16` and the rounding `_mm256_mulhrs_epi16`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `mulhi_epi16`

```rust
/// Multiplies the packed 16-bit integers in `a` and `b`, producing
/// intermediate 32-bit integers and returning the high 16 bits of the
/// intermediate integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mulhi_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm256_mulhi_epi16(a: __m256i, b: __m256i) -> __m256i;
```

## `mulhi_epu16`

```rust
/// Multiplies the packed unsigned 16-bit integers in `a` and `b`, producing
/// intermediate 32-bit integers and returning the high 16 bits of the
/// intermediate integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mulhi_epu16)
#[target_feature(enable = "avx2")]
pub fn _mm256_mulhi_epu16(a: __m256i, b: __m256i) -> __m256i;
```

## `mulhrs_epi16`

```rust
/// Multiplies packed 16-bit integers in `a` and `b`, producing
/// intermediate signed 32-bit integers. Truncate each intermediate
/// integer to the 18 most significant bits, round by adding 1, and
/// return bits `[16:1]`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mulhrs_epi16)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_mulhrs_epi16(a: __m256i, b: __m256i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L2235).
