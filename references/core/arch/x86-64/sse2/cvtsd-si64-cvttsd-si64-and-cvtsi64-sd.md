# SSE2: `f64` and `i64` with `_mm_cvtsd_si64`, `_mm_cvttsd_si64`, `_mm_cvtsi64_sd` and their `x` aliases

SSE2 intrinsics, `std::arch::x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtsd_si64`

```rust
/// Converts the lower double-precision (64-bit) floating-point element in a to
/// a 64-bit integer.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtsd_si64)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cvtsd_si64(a: __m128d) -> i64;
```

## `cvtsd_si64x`

```rust
/// Alias for `_mm_cvtsd_si64`
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtsd_si64x)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cvtsd_si64x(a: __m128d) -> i64;
```

## `cvttsd_si64`

```rust
/// Converts the lower double-precision (64-bit) floating-point element in `a`
/// to a 64-bit integer with truncation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvttsd_si64)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cvttsd_si64(a: __m128d) -> i64;
```

## `cvttsd_si64x`

```rust
/// Alias for `_mm_cvttsd_si64`
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvttsd_si64x)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cvttsd_si64x(a: __m128d) -> i64;
```

## `cvtsi64_sd`

```rust
/// Returns `a` with its lower element replaced by `b` after converting it to
/// an `f64`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtsi64_sd)
#[target_feature(enable = "sse2")]
pub fn _mm_cvtsi64_sd(a: __m128d, b: i64) -> __m128d;
```

## `cvtsi64x_sd`

```rust
/// Returns `a` with its lower element replaced by `b` after converting it to
/// an `f64`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtsi64x_sd)
#[target_feature(enable = "sse2")]
pub fn _mm_cvtsi64x_sd(a: __m128d, b: i64) -> __m128d;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/sse2.rs#L24).
