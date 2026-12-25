# SSE2: interleaving low halves with `_mm_unpacklo_epi8`, `_mm_unpacklo_epi16`, `_mm_unpacklo_epi32` and `_mm_unpacklo_epi64`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `unpacklo_epi8`

```rust
/// Unpacks and interleave 8-bit integers from the low half of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_unpacklo_epi8)
#[target_feature(enable = "sse2")]
pub fn _mm_unpacklo_epi8(a: __m128i, b: __m128i) -> __m128i;
```

## `unpacklo_epi16`

```rust
/// Unpacks and interleave 16-bit integers from the low half of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_unpacklo_epi16)
#[target_feature(enable = "sse2")]
pub fn _mm_unpacklo_epi16(a: __m128i, b: __m128i) -> __m128i;
```

## `unpacklo_epi32`

```rust
/// Unpacks and interleave 32-bit integers from the low half of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_unpacklo_epi32)
#[target_feature(enable = "sse2")]
pub fn _mm_unpacklo_epi32(a: __m128i, b: __m128i) -> __m128i;
```

## `unpacklo_epi64`

```rust
/// Unpacks and interleave 64-bit integers from the low half of `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_unpacklo_epi64)
#[target_feature(enable = "sse2")]
pub fn _mm_unpacklo_epi64(a: __m128i, b: __m128i) -> __m128i;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L1736).
