# SSE4.1: larger of two integers with `_mm_max_epi8`, `_mm_max_epu16`, `_mm_max_epi32` and `_mm_max_epu32`

SSE4.1 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `max_epi8`

```rust
/// Compares packed 8-bit integers in `a` and `b` and returns packed maximum
/// values in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_max_epi8)
#[target_feature(enable = "sse4.1")]
pub fn _mm_max_epi8(a: __m128i, b: __m128i) -> __m128i;
```

## `max_epu16`

```rust
/// Compares packed unsigned 16-bit integers in `a` and `b`, and returns packed
/// maximum.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_max_epu16)
#[target_feature(enable = "sse4.1")]
pub fn _mm_max_epu16(a: __m128i, b: __m128i) -> __m128i;
```

## `max_epi32`

```rust
/// Compares packed 32-bit integers in `a` and `b`, and returns packed maximum
/// values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_max_epi32)
#[target_feature(enable = "sse4.1")]
pub fn _mm_max_epi32(a: __m128i, b: __m128i) -> __m128i;
```

## `max_epu32`

```rust
/// Compares packed unsigned 32-bit integers in `a` and `b`, and returns packed
/// maximum values.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_max_epu32)
#[target_feature(enable = "sse4.1")]
pub fn _mm_max_epu32(a: __m128i, b: __m128i) -> __m128i;
```

Source: [`sse41.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse41.rs#L326).
