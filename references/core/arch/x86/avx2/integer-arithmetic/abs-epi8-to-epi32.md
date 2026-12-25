# AVX2: absolute values with `_mm256_abs_epi8`, `_mm256_abs_epi16` and `_mm256_abs_epi32`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `abs_epi8`

```rust
/// Computes the absolute values of packed 8-bit integers in `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_abs_epi8)
#[target_feature(enable = "avx2")]
pub fn _mm256_abs_epi8(a: __m256i) -> __m256i;
```

## `abs_epi16`

```rust
/// Computes the absolute values of packed 16-bit integers in `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_abs_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm256_abs_epi16(a: __m256i) -> __m256i;
```

## `abs_epi32`

```rust
/// Computes the absolute values of packed 32-bit integers in `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_abs_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm256_abs_epi32(a: __m256i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L67).
