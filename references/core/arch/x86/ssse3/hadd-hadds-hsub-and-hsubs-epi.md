# SSSE3: horizontal integer arithmetic with `_mm_hadd_epi16`, `_mm_hadd_epi32`, `_mm_hadds_epi16`, `_mm_hsub_epi16`, `_mm_hsub_epi32` and `_mm_hsubs_epi16`

SSSE3 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `hadd_epi16`

```rust
/// Horizontally adds the adjacent pairs of values contained in 2 packed
/// 128-bit vectors of `[8 x i16]`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_hadd_epi16)
#[target_feature(enable = "ssse3")]
pub fn _mm_hadd_epi16(a: __m128i, b: __m128i) -> __m128i;
```

## `hadd_epi32`

```rust
/// Horizontally adds the adjacent pairs of values contained in 2 packed
/// 128-bit vectors of `[4 x i32]`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_hadd_epi32)
#[target_feature(enable = "ssse3")]
pub fn _mm_hadd_epi32(a: __m128i, b: __m128i) -> __m128i;
```

## `hadds_epi16`

```rust
/// Horizontally adds the adjacent pairs of values contained in 2 packed
/// 128-bit vectors of `[8 x i16]`. Positive sums greater than 7FFFh are
/// saturated to 7FFFh. Negative sums less than 8000h are saturated to 8000h.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_hadds_epi16)
// Stable since 1.27.0
#[target_feature(enable = "ssse3")]
pub fn _mm_hadds_epi16(a: __m128i, b: __m128i) -> __m128i;
```

## `hsub_epi16`

```rust
/// Horizontally subtract the adjacent pairs of values contained in 2
/// packed 128-bit vectors of `[8 x i16]`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_hsub_epi16)
#[target_feature(enable = "ssse3")]
pub fn _mm_hsub_epi16(a: __m128i, b: __m128i) -> __m128i;
```

## `hsub_epi32`

```rust
/// Horizontally subtract the adjacent pairs of values contained in 2
/// packed 128-bit vectors of `[4 x i32]`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_hsub_epi32)
#[target_feature(enable = "ssse3")]
pub fn _mm_hsub_epi32(a: __m128i, b: __m128i) -> __m128i;
```

## `hsubs_epi16`

```rust
/// Horizontally subtract the adjacent pairs of values contained in 2
/// packed 128-bit vectors of `[8 x i16]`. Positive differences greater than
/// 7FFFh are saturated to 7FFFh. Negative differences less than 8000h are
/// saturated to 8000h.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_hsubs_epi16)
// Stable since 1.27.0
#[target_feature(enable = "ssse3")]
pub fn _mm_hsubs_epi16(a: __m128i, b: __m128i) -> __m128i;
```

Source: [`ssse3.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/ssse3.rs#L171).
