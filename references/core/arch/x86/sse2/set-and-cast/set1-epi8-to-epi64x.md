# SSE2: broadcasting one integer with `_mm_set1_epi8`, `_mm_set1_epi16`, `_mm_set1_epi32` and `_mm_set1_epi64x`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `set1_epi8`

```rust
/// Broadcasts 8-bit integer `a` to all elements.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_set1_epi8)
#[target_feature(enable = "sse2")]
pub fn _mm_set1_epi8(a: i8) -> __m128i;
```

## `set1_epi16`

```rust
/// Broadcasts 16-bit integer `a` to all elements.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_set1_epi16)
#[target_feature(enable = "sse2")]
pub fn _mm_set1_epi16(a: i16) -> __m128i;
```

## `set1_epi32`

```rust
/// Broadcasts 32-bit integer `a` to all elements.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_set1_epi32)
#[target_feature(enable = "sse2")]
pub fn _mm_set1_epi32(a: i32) -> __m128i;
```

## `set1_epi64x`

```rust
/// Broadcasts 64-bit integer `a` to all elements.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_set1_epi64x)
#[target_feature(enable = "sse2")]
pub fn _mm_set1_epi64x(a: i64) -> __m128i;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L1220).
