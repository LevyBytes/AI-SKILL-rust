# SSE2: scalar compares in the `ucomi` form, `_mm_ucomieq_sd`, `_mm_ucomilt_sd`, `_mm_ucomile_sd`, `_mm_ucomigt_sd`, `_mm_ucomige_sd` and `_mm_ucomineq_sd`

SSE2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `ucomieq_sd`

```rust
/// Compares the lower element of `a` and `b` for equality.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_ucomieq_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_ucomieq_sd(a: __m128d, b: __m128d) -> i32;
```

## `ucomilt_sd`

```rust
/// Compares the lower element of `a` and `b` for less-than.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_ucomilt_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_ucomilt_sd(a: __m128d, b: __m128d) -> i32;
```

## `ucomile_sd`

```rust
/// Compares the lower element of `a` and `b` for less-than-or-equal.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_ucomile_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_ucomile_sd(a: __m128d, b: __m128d) -> i32;
```

## `ucomigt_sd`

```rust
/// Compares the lower element of `a` and `b` for greater-than.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_ucomigt_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_ucomigt_sd(a: __m128d, b: __m128d) -> i32;
```

## `ucomige_sd`

```rust
/// Compares the lower element of `a` and `b` for greater-than-or-equal.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_ucomige_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_ucomige_sd(a: __m128d, b: __m128d) -> i32;
```

## `ucomineq_sd`

```rust
/// Compares the lower element of `a` and `b` for not-equal.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_ucomineq_sd)
// Stable since 1.27.0
#[target_feature(enable = "sse2")]
pub fn _mm_ucomineq_sd(a: __m128d, b: __m128d) -> i32;
```

Source: [`sse2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse2.rs#L2378).
