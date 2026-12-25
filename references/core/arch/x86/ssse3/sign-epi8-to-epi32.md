# SSSE3: applying signs with `_mm_sign_epi8`, `_mm_sign_epi16` and `_mm_sign_epi32`

SSSE3 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `sign_epi8`

```rust
/// Negates packed 8-bit integers in `a` when the corresponding signed 8-bit
/// integer in `b` is negative, and returns the result.
/// Elements in result are zeroed out when the corresponding element in `b`
/// is zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_sign_epi8)
// Stable since 1.27.0
#[target_feature(enable = "ssse3")]
pub fn _mm_sign_epi8(a: __m128i, b: __m128i) -> __m128i;
```

## `sign_epi16`

```rust
/// Negates packed 16-bit integers in `a` when the corresponding signed 16-bit
/// integer in `b` is negative, and returns the results.
/// Elements in result are zeroed out when the corresponding element in `b`
/// is zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_sign_epi16)
// Stable since 1.27.0
#[target_feature(enable = "ssse3")]
pub fn _mm_sign_epi16(a: __m128i, b: __m128i) -> __m128i;
```

## `sign_epi32`

```rust
/// Negates packed 32-bit integers in `a` when the corresponding signed 32-bit
/// integer in `b` is negative, and returns the results.
/// Element in result are zeroed out when the corresponding element in `b`
/// is zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_sign_epi32)
// Stable since 1.27.0
#[target_feature(enable = "ssse3")]
pub fn _mm_sign_epi32(a: __m128i, b: __m128i) -> __m128i;
```

Source: [`ssse3.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/ssse3.rs#L315).
