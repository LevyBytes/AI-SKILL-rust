# AVX: blending floats with `_mm256_blend_pd`, `_mm256_blend_ps`, `_mm256_blendv_pd` and `_mm256_blendv_ps`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `blend_pd`

```rust
/// Blends packed double-precision (64-bit) floating-point elements from
/// `a` and `b` using control mask `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_blend_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_blend_pd(a: __m256d, b: __m256d, const IMM4: i32) -> __m256d;
```

## `blend_ps`

```rust
/// Blends packed single-precision (32-bit) floating-point elements from
/// `a` and `b` using control mask `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_blend_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_blend_ps(a: __m256, b: __m256, const IMM8: i32) -> __m256;
```

## `blendv_pd`

```rust
/// Blends packed double-precision (64-bit) floating-point elements from
/// `a` and `b` using `c` as a mask.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_blendv_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_blendv_pd(a: __m256d, b: __m256d, c: __m256d) -> __m256d;
```

## `blendv_ps`

```rust
/// Blends packed single-precision (32-bit) floating-point elements from
/// `a` and `b` using `c` as a mask.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_blendv_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_blendv_ps(a: __m256, b: __m256, c: __m256) -> __m256;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L511).
