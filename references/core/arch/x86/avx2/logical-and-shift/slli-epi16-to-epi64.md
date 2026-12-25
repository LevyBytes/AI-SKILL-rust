# AVX2: left shift by an immediate with `_mm256_slli_epi16`, `_mm256_slli_epi32` and `_mm256_slli_epi64`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `slli_epi16`

```rust
/// Shifts packed 16-bit integers in `a` left by `IMM8` while
/// shifting in zeros, return the results;
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_slli_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm256_slli_epi16(a: __m256i, const IMM8: i32) -> __m256i;
```

## `slli_epi32`

```rust
/// Shifts packed 32-bit integers in `a` left by `IMM8` while
/// shifting in zeros, return the results;
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_slli_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm256_slli_epi32(a: __m256i, const IMM8: i32) -> __m256i;
```

## `slli_epi64`

```rust
/// Shifts packed 64-bit integers in `a` left by `IMM8` while
/// shifting in zeros, return the results;
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_slli_epi64)
#[target_feature(enable = "avx2")]
pub fn _mm256_slli_epi64(a: __m256i, const IMM8: i32) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L2735).
