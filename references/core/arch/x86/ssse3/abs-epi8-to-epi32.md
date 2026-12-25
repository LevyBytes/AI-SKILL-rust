# SSSE3: absolute values with `_mm_abs_epi8`, `_mm_abs_epi16` and `_mm_abs_epi32`

SSSE3 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `abs_epi8`

```rust
/// Computes the absolute value of packed 8-bit signed integers in `a` and
/// return the unsigned results.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_abs_epi8)
#[target_feature(enable = "ssse3")]
pub fn _mm_abs_epi8(a: __m128i) -> __m128i;
```

## `abs_epi16`

```rust
/// Computes the absolute value of each of the packed 16-bit signed integers in
/// `a` and
/// return the 16-bit unsigned integer
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_abs_epi16)
#[target_feature(enable = "ssse3")]
pub fn _mm_abs_epi16(a: __m128i) -> __m128i;
```

## `abs_epi32`

```rust
/// Computes the absolute value of each of the packed 32-bit signed integers in
/// `a` and
/// return the 32-bit unsigned integer
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_abs_epi32)
#[target_feature(enable = "ssse3")]
pub fn _mm_abs_epi32(a: __m128i) -> __m128i;
```

Source: [`ssse3.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/ssse3.rs#L20).
