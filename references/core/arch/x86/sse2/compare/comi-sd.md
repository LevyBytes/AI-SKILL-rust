# SSE2: scalar compares that return an `i32`, `_mm_comieq_sd`, `_mm_comilt_sd`, `_mm_comile_sd`, `_mm_comigt_sd`, `_mm_comige_sd` and `_mm_comineq_sd`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `comieq_sd`

```rust
/// Compares the lower element of `a` and `b` for equality.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_comieq_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_comieq_sd(a: __m128d, b: __m128d) -> i32;
```

## `comilt_sd`

```rust
/// Compares the lower element of `a` and `b` for less-than.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_comilt_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_comilt_sd(a: __m128d, b: __m128d) -> i32;
```

## `comile_sd`

```rust
/// Compares the lower element of `a` and `b` for less-than-or-equal.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_comile_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_comile_sd(a: __m128d, b: __m128d) -> i32;
```

## `comigt_sd`

```rust
/// Compares the lower element of `a` and `b` for greater-than.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_comigt_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_comigt_sd(a: __m128d, b: __m128d) -> i32;
```

## `comige_sd`

```rust
/// Compares the lower element of `a` and `b` for greater-than-or-equal.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_comige_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_comige_sd(a: __m128d, b: __m128d) -> i32;
```

## `comineq_sd`

```rust
/// Compares the lower element of `a` and `b` for not-equal.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_comineq_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_comineq_sd(a: __m128d, b: __m128d) -> i32;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L2312).
