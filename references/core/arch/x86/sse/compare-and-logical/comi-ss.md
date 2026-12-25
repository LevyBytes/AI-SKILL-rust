# SSE: scalar compares that return `0` or `1`, `_mm_comieq_ss`, `_mm_comilt_ss`, `_mm_comile_ss`, `_mm_comigt_ss`, `_mm_comige_ss` and `_mm_comineq_ss`

SSE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `comieq_ss`

```rust
/// Compares two 32-bit floats from the low-order bits of `a` and `b`. Returns
/// `1` if they are equal, or `0` otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_comieq_ss)
#[target_feature(enable = "sse")]
pub fn _mm_comieq_ss(a: __m128, b: __m128) -> i32;
```

## `comilt_ss`

```rust
/// Compares two 32-bit floats from the low-order bits of `a` and `b`. Returns
/// `1` if the value from `a` is less than the one from `b`, or `0` otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_comilt_ss)
#[target_feature(enable = "sse")]
pub fn _mm_comilt_ss(a: __m128, b: __m128) -> i32;
```

## `comile_ss`

```rust
/// Compares two 32-bit floats from the low-order bits of `a` and `b`. Returns
/// `1` if the value from `a` is less than or equal to the one from `b`, or `0`
/// otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_comile_ss)
#[target_feature(enable = "sse")]
pub fn _mm_comile_ss(a: __m128, b: __m128) -> i32;
```

## `comigt_ss`

```rust
/// Compares two 32-bit floats from the low-order bits of `a` and `b`. Returns
/// `1` if the value from `a` is greater than the one from `b`, or `0`
/// otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_comigt_ss)
#[target_feature(enable = "sse")]
pub fn _mm_comigt_ss(a: __m128, b: __m128) -> i32;
```

## `comige_ss`

```rust
/// Compares two 32-bit floats from the low-order bits of `a` and `b`. Returns
/// `1` if the value from `a` is greater than or equal to the one from `b`, or
/// `0` otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_comige_ss)
#[target_feature(enable = "sse")]
pub fn _mm_comige_ss(a: __m128, b: __m128) -> i32;
```

## `comineq_ss`

```rust
/// Compares two 32-bit floats from the low-order bits of `a` and `b`. Returns
/// `1` if they are **not** equal, or `0` otherwise.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_comineq_ss)
#[target_feature(enable = "sse")]
pub fn _mm_comineq_ss(a: __m128, b: __m128) -> i32;
```

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L666).
