# AVX: rearranging one vector by a control vector with `_mm256_permutevar_pd` and `_mm256_permutevar_ps`, and the 128-bit forms

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `permutevar_pd`

```rust
/// Shuffles double-precision (64-bit) floating-point elements in `a`
/// within 256-bit lanes using the control in `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_permutevar_pd)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm256_permutevar_pd(a: __m256d, b: __m256i) -> __m256d;

/// Shuffles double-precision (64-bit) floating-point elements in `a`
/// using the control in `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_permutevar_pd)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm_permutevar_pd(a: __m128d, b: __m128i) -> __m128d;
```

## `permutevar_ps`

```rust
/// Shuffles single-precision (32-bit) floating-point elements in `a`
/// within 128-bit lanes using the control in `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_permutevar_ps)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm256_permutevar_ps(a: __m256, b: __m256i) -> __m256;

/// Shuffles single-precision (32-bit) floating-point elements in `a`
/// using the control in `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_permutevar_ps)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm_permutevar_ps(a: __m128, b: __m128i) -> __m128;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L1215).
