# AVX2: low half of products with `_mm256_mullo_epi16` and `_mm256_mullo_epi32`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `mullo_epi16`

```rust
/// Multiplies the packed 16-bit integers in `a` and `b`, producing
/// intermediate 32-bit integers, and returns the low 16 bits of the
/// intermediate integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mullo_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm256_mullo_epi16(a: __m256i, b: __m256i) -> __m256i;
```

## `mullo_epi32`

```rust
/// Multiplies the packed 32-bit integers in `a` and `b`, producing
/// intermediate 64-bit integers, and returns the low 32 bits of the
/// intermediate integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mullo_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm256_mullo_epi32(a: __m256i, b: __m256i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L2273).
