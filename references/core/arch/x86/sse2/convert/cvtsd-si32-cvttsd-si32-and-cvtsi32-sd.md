# SSE2: scalar `f64` and `i32` with `_mm_cvtsd_si32`, `_mm_cvttsd_si32` and `_mm_cvtsi32_sd`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtsd_si32`

```rust
/// Converts the lower double-precision (64-bit) floating-point element in a to
/// a 32-bit integer.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtsd_si32)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cvtsd_si32(a: __m128d) -> i32;
```

## `cvttsd_si32`

```rust
/// Converts the lower double-precision (64-bit) floating-point element in `a`
/// to a 32-bit integer with truncation.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvttsd_si32)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_cvttsd_si32(a: __m128d) -> i32;
```

## `cvtsi32_sd`

```rust
/// Returns `a` with its lower element replaced by `b` after converting it to
/// an `f64`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtsi32_sd)
#[target_feature(enable = "sse2")]
pub fn _mm_cvtsi32_sd(a: __m128d, b: i32) -> __m128d;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L2491).
