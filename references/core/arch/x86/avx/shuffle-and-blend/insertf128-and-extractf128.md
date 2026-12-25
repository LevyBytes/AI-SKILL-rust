# AVX: one 128-bit half with `_mm256_insertf128_pd`, `_mm256_insertf128_ps`, `_mm256_insertf128_si256`, `_mm256_extractf128_pd`, `_mm256_extractf128_ps` and `_mm256_extractf128_si256`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `insertf128_pd`

```rust
/// Copies `a` to result, then inserts 128 bits (composed of 2 packed
/// double-precision (64-bit) floating-point elements) from `b` into result
/// at the location specified by `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_insertf128_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_insertf128_pd(a: __m256d, b: __m128d, const IMM1: i32) -> __m256d;
```

## `insertf128_ps`

```rust
/// Copies `a` to result, then inserts 128 bits (composed of 4 packed
/// single-precision (32-bit) floating-point elements) from `b` into result
/// at the location specified by `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_insertf128_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_insertf128_ps(a: __m256, b: __m128, const IMM1: i32) -> __m256;
```

## `insertf128_si256`

```rust
/// Copies `a` to result, then inserts 128 bits from `b` into result
/// at the location specified by `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_insertf128_si256)
#[target_feature(enable = "avx")]
pub fn _mm256_insertf128_si256(a: __m256i, b: __m128i, const IMM1: i32) -> __m256i;
```

## `extractf128_pd`

```rust
/// Extracts 128 bits (composed of 2 packed double-precision (64-bit)
/// floating-point elements) from `a`, selected with `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_extractf128_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_extractf128_pd(a: __m256d, const IMM1: i32) -> __m128d;
```

## `extractf128_ps`

```rust
/// Extracts 128 bits (composed of 4 packed single-precision (32-bit)
/// floating-point elements) from `a`, selected with `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_extractf128_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_extractf128_ps(a: __m256, const IMM1: i32) -> __m128;
```

## `extractf128_si256`

```rust
/// Extracts 128 bits (composed of integer data) from `a`, selected with `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_extractf128_si256)
#[target_feature(enable = "avx")]
pub fn _mm256_extractf128_si256(a: __m256i, const IMM1: i32) -> __m128i;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L1458).
