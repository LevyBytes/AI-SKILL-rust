# SSE: approximate reciprocals with `_mm_rcp_ps` and `_mm_rcp_ss`, and reciprocal square roots with `_mm_rsqrt_ps` and `_mm_rsqrt_ss`

SSE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `rcp_ps`

```rust
/// Returns the approximate reciprocal of packed single-precision (32-bit)
/// floating-point elements in `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_rcp_ps)
#[target_feature(enable = "sse")]
pub fn _mm_rcp_ps(a: __m128) -> __m128;
```

## `rcp_ss`

```rust
/// Returns the approximate reciprocal of the first single-precision
/// (32-bit) floating-point element in `a`, the other elements are unchanged.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_rcp_ss)
#[target_feature(enable = "sse")]
pub fn _mm_rcp_ss(a: __m128) -> __m128;
```

## `rsqrt_ps`

```rust
/// Returns the approximate reciprocal square root of packed single-precision
/// (32-bit) floating-point elements in `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_rsqrt_ps)
#[target_feature(enable = "sse")]
pub fn _mm_rsqrt_ps(a: __m128) -> __m128;
```

## `rsqrt_ss`

```rust
/// Returns the approximate reciprocal square root of the first single-precision
/// (32-bit) floating-point element in `a`, the other elements are unchanged.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_rsqrt_ss)
#[target_feature(enable = "sse")]
pub fn _mm_rsqrt_ss(a: __m128) -> __m128;
```

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L161).
