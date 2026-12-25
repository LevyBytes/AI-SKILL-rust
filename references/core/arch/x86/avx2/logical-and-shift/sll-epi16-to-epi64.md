# AVX2: left shift by a register count with `_mm256_sll_epi16`, `_mm256_sll_epi32` and `_mm256_sll_epi64`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `sll_epi16`

```rust
/// Shifts packed 16-bit integers in `a` left by `count` while
/// shifting in zeros, and returns the result
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_sll_epi16)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_sll_epi16(a: __m256i, count: __m128i) -> __m256i;
```

## `sll_epi32`

```rust
/// Shifts packed 32-bit integers in `a` left by `count` while
/// shifting in zeros, and returns the result
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_sll_epi32)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_sll_epi32(a: __m256i, count: __m128i) -> __m256i;
```

## `sll_epi64`

```rust
/// Shifts packed 64-bit integers in `a` left by `count` while
/// shifting in zeros, and returns the result
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_sll_epi64)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_sll_epi64(a: __m256i, count: __m128i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L2697).
