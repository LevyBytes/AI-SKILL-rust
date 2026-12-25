# SSE3: horizontal float arithmetic with `_mm_hadd_ps`, `_mm_hadd_pd`, `_mm_hsub_ps` and `_mm_hsub_pd`

SSE3 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `hadd_ps`

```rust
/// Horizontally adds adjacent pairs of single-precision (32-bit)
/// floating-point elements in `a` and `b`, and pack the results.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_hadd_ps)
#[target_feature(enable = "sse3")]
pub fn _mm_hadd_ps(a: __m128, b: __m128) -> __m128;
```

## `hadd_pd`

```rust
/// Horizontally adds adjacent pairs of double-precision (64-bit)
/// floating-point elements in `a` and `b`, and pack the results.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_hadd_pd)
#[target_feature(enable = "sse3")]
pub fn _mm_hadd_pd(a: __m128d, b: __m128d) -> __m128d;
```

## `hsub_ps`

```rust
/// Horizontally adds adjacent pairs of single-precision (32-bit)
/// floating-point elements in `a` and `b`, and pack the results.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_hsub_ps)
#[target_feature(enable = "sse3")]
pub fn _mm_hsub_ps(a: __m128, b: __m128) -> __m128;
```

## `hsub_pd`

```rust
/// Horizontally subtract adjacent pairs of double-precision (64-bit)
/// floating-point elements in `a` and `b`, and pack the results.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_hsub_pd)
#[target_feature(enable = "sse3")]
pub fn _mm_hsub_pd(a: __m128d, b: __m128d) -> __m128d;
```

Source: [`sse3.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse3.rs#L73).
