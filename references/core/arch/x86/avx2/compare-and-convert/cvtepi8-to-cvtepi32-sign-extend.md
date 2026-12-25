# AVX2: sign-extending integers with `_mm256_cvtepi8_epi16`, `_mm256_cvtepi8_epi32`, `_mm256_cvtepi8_epi64`, `_mm256_cvtepi16_epi32`, `_mm256_cvtepi16_epi64` and `_mm256_cvtepi32_epi64`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtepi8_epi16`

```rust
/// Sign-extend 8-bit integers to 16-bit integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtepi8_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm256_cvtepi8_epi16(a: __m128i) -> __m256i;
```

## `cvtepi8_epi32`

```rust
/// Sign-extend 8-bit integers to 32-bit integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtepi8_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm256_cvtepi8_epi32(a: __m128i) -> __m256i;
```

## `cvtepi8_epi64`

```rust
/// Sign-extend 8-bit integers to 64-bit integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtepi8_epi64)
#[target_feature(enable = "avx2")]
pub fn _mm256_cvtepi8_epi64(a: __m128i) -> __m256i;
```

## `cvtepi16_epi32`

```rust
/// Sign-extend 16-bit integers to 32-bit integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtepi16_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm256_cvtepi16_epi32(a: __m128i) -> __m256i;
```

## `cvtepi16_epi64`

```rust
/// Sign-extend 16-bit integers to 64-bit integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtepi16_epi64)
#[target_feature(enable = "avx2")]
pub fn _mm256_cvtepi16_epi64(a: __m128i) -> __m256i;
```

## `cvtepi32_epi64`

```rust
/// Sign-extend 32-bit integers to 64-bit integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtepi32_epi64)
#[target_feature(enable = "avx2")]
pub fn _mm256_cvtepi32_epi64(a: __m128i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L798).
