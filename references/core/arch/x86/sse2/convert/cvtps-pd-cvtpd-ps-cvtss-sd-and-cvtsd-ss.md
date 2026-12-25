# SSE2: between `f32` and `f64` with `_mm_cvtps_pd`, `_mm_cvtpd_ps`, `_mm_cvtss_sd` and `_mm_cvtsd_ss`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtps_pd`

```rust
/// Converts packed single-precision (32-bit) floating-point elements in `a` to
/// packed
/// double-precision (64-bit) floating-point elements.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtps_pd)
#[target_feature(enable = "sse2")]
pub fn _mm_cvtps_pd(a: __m128) -> __m128d;
```

## `cvtpd_ps`

```rust
/// Converts packed double-precision (64-bit) floating-point elements in `a` to
/// packed single-precision (32-bit) floating-point elements
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtpd_ps)
#[target_feature(enable = "sse2")]
pub fn _mm_cvtpd_ps(a: __m128d) -> __m128;
```

## `cvtss_sd`

```rust
/// Converts the lower single-precision (32-bit) floating-point element in `b`
/// to a double-precision (64-bit) floating-point element, store the result in
/// the lower element of the return value, and copies the upper element from `a`
/// to the upper element the return value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtss_sd)
#[target_feature(enable = "sse2")]
pub fn _mm_cvtss_sd(a: __m128d, b: __m128) -> __m128d;
```

## `cvtsd_ss`

```rust
/// Converts the lower double-precision (64-bit) floating-point element in `b`
/// to a single-precision (32-bit) floating-point element, store the result in
/// the lower element of the return value, and copies the upper element from `a`
/// to the upper element the return value.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtsd_ss)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cvtsd_ss(a: __m128, b: __m128d) -> __m128;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L2464).
