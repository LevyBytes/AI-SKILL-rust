# SSE: quiet scalar ordering `_mm_ucomilt_ss`, `_mm_ucomile_ss`, `_mm_ucomigt_ss` and `_mm_ucomige_ss`

SSE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `ucomilt_ss`

```rust
/// Compares two 32-bit floats from the low-order bits of `a` and `b`. Returns
/// `1` if the value from `a` is less than the one from `b`, or `0` otherwise.
/// This instruction will not signal an exception if either argument is a quiet
/// NaN.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_ucomilt_ss)
#[target_feature(enable = "sse")]
pub fn _mm_ucomilt_ss(a: __m128, b: __m128) -> i32;
```

## `ucomile_ss`

```rust
/// Compares two 32-bit floats from the low-order bits of `a` and `b`. Returns
/// `1` if the value from `a` is less than or equal to the one from `b`, or `0`
/// otherwise. This instruction will not signal an exception if either argument
/// is a quiet NaN.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_ucomile_ss)
#[target_feature(enable = "sse")]
pub fn _mm_ucomile_ss(a: __m128, b: __m128) -> i32;
```

## `ucomigt_ss`

```rust
/// Compares two 32-bit floats from the low-order bits of `a` and `b`. Returns
/// `1` if the value from `a` is greater than the one from `b`, or `0`
/// otherwise. This instruction will not signal an exception if either argument
/// is a quiet NaN.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_ucomigt_ss)
#[target_feature(enable = "sse")]
pub fn _mm_ucomigt_ss(a: __m128, b: __m128) -> i32;
```

## `ucomige_ss`

```rust
/// Compares two 32-bit floats from the low-order bits of `a` and `b`. Returns
/// `1` if the value from `a` is greater than or equal to the one from `b`, or
/// `0` otherwise. This instruction will not signal an exception if either
/// argument is a quiet NaN.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_ucomige_ss)
#[target_feature(enable = "sse")]
pub fn _mm_ucomige_ss(a: __m128, b: __m128) -> i32;
```

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L756).
