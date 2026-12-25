# AVX: selecting 128-bit halves of two vectors with `_mm256_permute2f128_pd`, `_mm256_permute2f128_ps` and `_mm256_permute2f128_si256`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `permute2f128_pd`

```rust
/// Shuffles 256 bits (composed of 4 packed double-precision (64-bit)
/// floating-point elements) selected by `imm8` from `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_permute2f128_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_permute2f128_pd(a: __m256d, b: __m256d, const IMM8: i32) -> __m256d;
```

## `permute2f128_ps`

```rust
/// Shuffles 256 bits (composed of 8 packed single-precision (32-bit)
/// floating-point elements) selected by `imm8` from `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_permute2f128_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_permute2f128_ps(a: __m256, b: __m256, const IMM8: i32) -> __m256;
```

## `permute2f128_si256`

```rust
/// Shuffles 128-bits (composed of integer data) selected by `imm8`
/// from `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_permute2f128_si256)
#[target_feature(enable = "avx")]
pub fn _mm256_permute2f128_si256(a: __m256i, b: __m256i, const IMM8: i32) -> __m256i;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L1306).
