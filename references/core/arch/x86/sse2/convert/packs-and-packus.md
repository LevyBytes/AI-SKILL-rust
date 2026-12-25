# SSE2: narrowing with saturation, `_mm_packs_epi16`, `_mm_packs_epi32` and `_mm_packus_epi16`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `packs_epi16`

```rust
/// Converts packed 16-bit integers from `a` and `b` to packed 8-bit integers
/// using signed saturation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_packs_epi16)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_packs_epi16(a: __m128i, b: __m128i) -> __m128i;
```

## `packs_epi32`

```rust
/// Converts packed 32-bit integers from `a` and `b` to packed 16-bit integers
/// using signed saturation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_packs_epi32)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_packs_epi32(a: __m128i, b: __m128i) -> __m128i;
```

## `packus_epi16`

```rust
/// Converts packed 16-bit integers from `a` and `b` to packed 8-bit integers
/// using unsigned saturation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_packus_epi16)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_packus_epi16(a: __m128i, b: __m128i) -> __m128i;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L1502).
