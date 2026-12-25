# SSE4.1: zero-extending integers with `_mm_cvtepu8_epi16`, `_mm_cvtepu8_epi32`, `_mm_cvtepu8_epi64`, `_mm_cvtepu16_epi32`, `_mm_cvtepu16_epi64` and `_mm_cvtepu32_epi64`

SSE4.1 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtepu8_epi16`

```rust
/// Zeroes extend packed unsigned 8-bit integers in `a` to packed 16-bit integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtepu8_epi16)
#[target_feature(enable = "sse4.1")]
pub fn _mm_cvtepu8_epi16(a: __m128i) -> __m128i;
```

## `cvtepu8_epi32`

```rust
/// Zeroes extend packed unsigned 8-bit integers in `a` to packed 32-bit integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtepu8_epi32)
#[target_feature(enable = "sse4.1")]
pub fn _mm_cvtepu8_epi32(a: __m128i) -> __m128i;
```

## `cvtepu8_epi64`

```rust
/// Zeroes extend packed unsigned 8-bit integers in `a` to packed 64-bit integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtepu8_epi64)
#[target_feature(enable = "sse4.1")]
pub fn _mm_cvtepu8_epi64(a: __m128i) -> __m128i;
```

## `cvtepu16_epi32`

```rust
/// Zeroes extend packed unsigned 16-bit integers in `a`
/// to packed 32-bit integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtepu16_epi32)
#[target_feature(enable = "sse4.1")]
pub fn _mm_cvtepu16_epi32(a: __m128i) -> __m128i;
```

## `cvtepu16_epi64`

```rust
/// Zeroes extend packed unsigned 16-bit integers in `a`
/// to packed 64-bit integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtepu16_epi64)
#[target_feature(enable = "sse4.1")]
pub fn _mm_cvtepu16_epi64(a: __m128i) -> __m128i;
```

## `cvtepu32_epi64`

```rust
/// Zeroes extend packed unsigned 32-bit integers in `a`
/// to packed 64-bit integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtepu32_epi64)
#[target_feature(enable = "sse4.1")]
pub fn _mm_cvtepu32_epi64(a: __m128i) -> __m128i;
```

Source: [`sse41.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse41.rs#L550).
