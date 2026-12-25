# SSE4.1: sign-extending integers with `_mm_cvtepi8_epi16`, `_mm_cvtepi8_epi32`, `_mm_cvtepi8_epi64`, `_mm_cvtepi16_epi32`, `_mm_cvtepi16_epi64` and `_mm_cvtepi32_epi64`

SSE4.1 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtepi8_epi16`

```rust
/// Sign extend packed 8-bit integers in `a` to packed 16-bit integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtepi8_epi16)
#[target_feature(enable = "sse4.1")]
pub fn _mm_cvtepi8_epi16(a: __m128i) -> __m128i;
```

## `cvtepi8_epi32`

```rust
/// Sign extend packed 8-bit integers in `a` to packed 32-bit integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtepi8_epi32)
#[target_feature(enable = "sse4.1")]
pub fn _mm_cvtepi8_epi32(a: __m128i) -> __m128i;
```

## `cvtepi8_epi64`

```rust
/// Sign extend packed 8-bit integers in the low 8 bytes of `a` to packed
/// 64-bit integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtepi8_epi64)
#[target_feature(enable = "sse4.1")]
pub fn _mm_cvtepi8_epi64(a: __m128i) -> __m128i;
```

## `cvtepi16_epi32`

```rust
/// Sign extend packed 16-bit integers in `a` to packed 32-bit integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtepi16_epi32)
#[target_feature(enable = "sse4.1")]
pub fn _mm_cvtepi16_epi32(a: __m128i) -> __m128i;
```

## `cvtepi16_epi64`

```rust
/// Sign extend packed 16-bit integers in `a` to packed 64-bit integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtepi16_epi64)
#[target_feature(enable = "sse4.1")]
pub fn _mm_cvtepi16_epi64(a: __m128i) -> __m128i;
```

## `cvtepi32_epi64`

```rust
/// Sign extend packed 32-bit integers in `a` to packed 64-bit integers
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtepi32_epi64)
#[target_feature(enable = "sse4.1")]
pub fn _mm_cvtepi32_epi64(a: __m128i) -> __m128i;
```

Source: [`sse41.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse41.rs#L453).
