# SSE4.1: rounding down with `_mm_floor_pd`, `_mm_floor_ps`, `_mm_floor_sd` and `_mm_floor_ss`

SSE4.1 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `floor_pd`

```rust
/// Round the packed double-precision (64-bit) floating-point elements in `a`
/// down to an integer value, and stores the results as packed double-precision
/// floating-point elements.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_floor_pd)
#[target_feature(enable = "sse4.1")]
pub fn _mm_floor_pd(a: __m128d) -> __m128d;
```

## `floor_ps`

```rust
/// Round the packed single-precision (32-bit) floating-point elements in `a`
/// down to an integer value, and stores the results as packed single-precision
/// floating-point elements.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_floor_ps)
#[target_feature(enable = "sse4.1")]
pub fn _mm_floor_ps(a: __m128) -> __m128;
```

## `floor_sd`

```rust
/// Round the lower double-precision (64-bit) floating-point element in `b`
/// down to an integer value, store the result as a double-precision
/// floating-point element in the lower element of the intrinsic result,
/// and copies the upper element from `a` to the upper element of the intrinsic
/// result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_floor_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse4.1")]
pub fn _mm_floor_sd(a: __m128d, b: __m128d) -> __m128d;
```

## `floor_ss`

```rust
/// Round the lower single-precision (32-bit) floating-point element in `b`
/// down to an integer value, store the result as a single-precision
/// floating-point element in the lower element of the intrinsic result,
/// and copies the upper 3 packed elements from `a` to the upper elements
/// of the intrinsic result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_floor_ss)
// Stable since 1.27.0
#[target_feature(enable = "sse4.1")]
pub fn _mm_floor_ss(a: __m128, b: __m128) -> __m128;
```

Source: [`sse41.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse41.rs#L691).
