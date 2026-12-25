# FMA: `a * b + c` with `_mm_fmadd_pd`, `_mm_fmadd_ps`, `_mm_fmadd_sd`, `_mm_fmadd_ss`, `_mm256_fmadd_pd` and `_mm256_fmadd_ps`

FMA intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`.

## `fmadd_pd`

```rust
/// Multiplies packed double-precision (64-bit) floating-point elements in `a`
/// and `b`, and add the intermediate result to packed elements in `c`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_fmadd_pd)
#[target_feature(enable = "fma")]
pub fn _mm_fmadd_pd(a: __m128d, b: __m128d, c: __m128d) -> __m128d;

/// Multiplies packed double-precision (64-bit) floating-point elements in `a`
/// and `b`, and add the intermediate result to packed elements in `c`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_fmadd_pd)
#[target_feature(enable = "fma")]
pub fn _mm256_fmadd_pd(a: __m256d, b: __m256d, c: __m256d) -> __m256d;
```

## `fmadd_ps`

```rust
/// Multiplies packed single-precision (32-bit) floating-point elements in `a`
/// and `b`, and add the intermediate result to packed elements in `c`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_fmadd_ps)
#[target_feature(enable = "fma")]
pub fn _mm_fmadd_ps(a: __m128, b: __m128, c: __m128) -> __m128;

/// Multiplies packed single-precision (32-bit) floating-point elements in `a`
/// and `b`, and add the intermediate result to packed elements in `c`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_fmadd_ps)
#[target_feature(enable = "fma")]
pub fn _mm256_fmadd_ps(a: __m256, b: __m256, c: __m256) -> __m256;
```

## `fmadd_sd`

```rust
/// Multiplies the lower double-precision (64-bit) floating-point elements in
/// `a` and `b`, and add the intermediate result to the lower element in `c`.
/// Stores the result in the lower element of the returned value, and copy the
/// upper element from `a` to the upper elements of the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_fmadd_sd)
#[target_feature(enable = "fma")]
pub fn _mm_fmadd_sd(a: __m128d, b: __m128d, c: __m128d) -> __m128d;
```

## `fmadd_ss`

```rust
/// Multiplies the lower single-precision (32-bit) floating-point elements in
/// `a` and `b`, and add the intermediate result to the lower element in `c`.
/// Stores the result in the lower element of the returned value, and copy the
/// 3 upper elements from `a` to the upper elements of the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_fmadd_ss)
#[target_feature(enable = "fma")]
pub fn _mm_fmadd_ss(a: __m128, b: __m128, c: __m128) -> __m128;
```

Source: [`fma.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/fma.rs#L37).
