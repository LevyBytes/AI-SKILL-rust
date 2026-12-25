# AVX2: any order of eight 32-bit lanes with `_mm256_permutevar8x32_epi32` and `_mm256_permutevar8x32_ps`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `permutevar8x32_epi32`

```rust
/// Permutes packed 32-bit integers from `a` according to the content of `b`.
///
/// The last 3 bits of each integer of `b` are used as addresses into the 8
/// integers of `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_permutevar8x32_epi32)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_permutevar8x32_epi32(a: __m256i, b: __m256i) -> __m256i;
```

## `permutevar8x32_ps`

```rust
/// Shuffles eight 32-bit floating-point elements in `a` across lanes using
/// the corresponding 32-bit integer index in `idx`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_permutevar8x32_ps)
// Stable since 1.27.0
#[target_feature(enable = "avx2")]
pub fn _mm256_permutevar8x32_ps(a: __m256, idx: __m256i) -> __m256;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L2376).
