# SSE2: packed floats to `i32` with `_mm_cvtps_epi32` and `_mm_cvtpd_epi32`, and with truncation `_mm_cvttps_epi32` and `_mm_cvttpd_epi32`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtps_epi32`

```rust
/// Converts packed single-precision (32-bit) floating-point elements in `a`
/// to packed 32-bit integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtps_epi32)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cvtps_epi32(a: __m128) -> __m128i;
```

## `cvtpd_epi32`

```rust
/// Converts packed double-precision (64-bit) floating-point elements in `a` to
/// packed 32-bit integers.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtpd_epi32)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cvtpd_epi32(a: __m128d) -> __m128i;
```

## `cvttps_epi32`

```rust
/// Converts packed single-precision (32-bit) floating-point elements in `a` to
/// packed 32-bit integers with truncation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvttps_epi32)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cvttps_epi32(a: __m128) -> __m128i;
```

## `cvttpd_epi32`

```rust
/// Converts packed double-precision (64-bit) floating-point elements in `a` to
/// packed 32-bit integers with truncation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvttpd_epi32)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cvttpd_epi32(a: __m128d) -> __m128i;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L1069).
