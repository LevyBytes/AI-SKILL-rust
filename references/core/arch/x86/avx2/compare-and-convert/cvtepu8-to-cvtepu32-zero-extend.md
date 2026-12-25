# AVX2: zero-extending integers with `_mm256_cvtepu8_epi16`, `_mm256_cvtepu8_epi32`, `_mm256_cvtepu8_epi64`, `_mm256_cvtepu16_epi32`, `_mm256_cvtepu16_epi64` and `_mm256_cvtepu32_epi64`

AVX2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtepu8_epi16`

```rust
/// Zero-extend unsigned 8-bit integers in `a` to 16-bit integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtepu8_epi16)
#[target_feature(enable = "avx2")]
pub fn _mm256_cvtepu8_epi16(a: __m128i) -> __m256i;
```

## `cvtepu8_epi32`

```rust
/// Zero-extend the lower eight unsigned 8-bit integers in `a` to 32-bit
/// integers. The upper eight elements of `a` are unused.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtepu8_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm256_cvtepu8_epi32(a: __m128i) -> __m256i;
```

## `cvtepu8_epi64`

```rust
/// Zero-extend the lower four unsigned 8-bit integers in `a` to 64-bit
/// integers. The upper twelve elements of `a` are unused.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtepu8_epi64)
#[target_feature(enable = "avx2")]
pub fn _mm256_cvtepu8_epi64(a: __m128i) -> __m256i;
```

## `cvtepu16_epi32`

```rust
/// Zeroes extend packed unsigned 16-bit integers in `a` to packed 32-bit
/// integers, and stores the results in `dst`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtepu16_epi32)
#[target_feature(enable = "avx2")]
pub fn _mm256_cvtepu16_epi32(a: __m128i) -> __m256i;
```

## `cvtepu16_epi64`

```rust
/// Zero-extend the lower four unsigned 16-bit integers in `a` to 64-bit
/// integers. The upper four elements of `a` are unused.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtepu16_epi64)
#[target_feature(enable = "avx2")]
pub fn _mm256_cvtepu16_epi64(a: __m128i) -> __m256i;
```

## `cvtepu32_epi64`

```rust
/// Zero-extend unsigned 32-bit integers in `a` to 64-bit integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtepu32_epi64)
#[target_feature(enable = "avx2")]
pub fn _mm256_cvtepu32_epi64(a: __m128i) -> __m256i;
```

Source: [`avx2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx2.rs#L884).
