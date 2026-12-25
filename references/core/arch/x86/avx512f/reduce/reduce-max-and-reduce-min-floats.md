# AVX-512F: largest and smallest float lane with `reduce_max_ps`, `reduce_max_pd`, `reduce_min_ps` and `reduce_min_pd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `reduce_max_ps`

```rust
/// Reduce the packed single-precision (32-bit) floating-point elements in a by maximum. Returns the maximum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_max_ps&expand=4586)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_max_ps(a: __m512) -> f32;

/// Reduce the packed single-precision (32-bit) floating-point elements in a by maximum using mask k. Returns the maximum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_max_ps&expand=4585)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_max_ps(k: __mmask16, a: __m512) -> f32;
```

## `reduce_max_pd`

```rust
/// Reduce the packed double-precision (64-bit) floating-point elements in a by maximum. Returns the maximum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_max_pd&expand=4584)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_max_pd(a: __m512d) -> f64;

/// Reduce the packed double-precision (64-bit) floating-point elements in a by maximum using mask k. Returns the maximum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_max_pd&expand=4583)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_max_pd(k: __mmask8, a: __m512d) -> f64;
```

## `reduce_min_ps`

```rust
/// Reduce the packed single-precision (32-bit) floating-point elements in a by minimum. Returns the minimum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_min_ps&expand=4598)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_min_ps(a: __m512) -> f32;

/// Reduce the packed single-precision (32-bit) floating-point elements in a by maximum using mask k. Returns the minimum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_min_ps&expand=4597)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_min_ps(k: __mmask16, a: __m512) -> f32;
```

## `reduce_min_pd`

```rust
/// Reduce the packed double-precision (64-bit) floating-point elements in a by minimum. Returns the minimum of all elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_reduce_min_pd&expand=4596)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_reduce_min_pd(a: __m512d) -> f64;

/// Reduce the packed double-precision (64-bit) floating-point elements in a by maximum using mask k. Returns the minimum of all active elements in a.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_reduce_min_pd&expand=4595)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_reduce_min_pd(k: __mmask8, a: __m512d) -> f64;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L35038).
