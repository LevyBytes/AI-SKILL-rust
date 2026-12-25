# SSE4.1: blending floats with `_mm_blend_pd`, `_mm_blend_ps`, `_mm_blendv_pd` and `_mm_blendv_ps`

SSE4.1 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `blend_pd`

```rust
/// Blend packed double-precision (64-bit) floating-point elements from `a`
/// and `b` using control mask `IMM2`
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_blend_pd)
#[target_feature(enable = "sse4.1")]
pub fn _mm_blend_pd(a: __m128d, b: __m128d, const IMM2: i32) -> __m128d;
```

## `blend_ps`

```rust
/// Blend packed single-precision (32-bit) floating-point elements from `a`
/// and `b` using mask `IMM4`
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_blend_ps)
#[target_feature(enable = "sse4.1")]
pub fn _mm_blend_ps(a: __m128, b: __m128, const IMM4: i32) -> __m128;
```

## `blendv_pd`

```rust
/// Blend packed double-precision (64-bit) floating-point elements from `a`
/// and `b` using `mask`
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_blendv_pd)
#[target_feature(enable = "sse4.1")]
pub fn _mm_blendv_pd(a: __m128d, b: __m128d, mask: __m128d) -> __m128d;
```

## `blendv_ps`

```rust
/// Blend packed single-precision (32-bit) floating-point elements from `a`
/// and `b` using `mask`
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_blendv_ps)
#[target_feature(enable = "sse4.1")]
pub fn _mm_blendv_ps(a: __m128, b: __m128, mask: __m128) -> __m128;
```

Source: [`sse41.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse41.rs#L148).
