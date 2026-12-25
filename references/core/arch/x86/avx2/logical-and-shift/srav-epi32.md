# AVX2: arithmetic right shift by per-lane counts with `_mm256_srav_epi32` and `_mm_srav_epi32`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `srav_epi32`

```rust
/// Shifts packed 32-bit integers in `a` right by the amount specified by the
/// corresponding element in `count` while shifting in sign bits.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_srav_epi32)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm_srav_epi32(a: __m128i, count: __m128i) -> __m128i;

/// Shifts packed 32-bit integers in `a` right by the amount specified by the
/// corresponding element in `count` while shifting in sign bits.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_srav_epi32)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_srav_epi32(a: __m256i, count: __m256i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L2979).
