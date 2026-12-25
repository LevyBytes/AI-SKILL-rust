# AVX: smaller of two floats with `_mm256_min_pd` and `_mm256_min_ps`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `min_pd`

```rust
/// Compares packed double-precision (64-bit) floating-point elements
/// in `a` and `b`, and returns packed minimum values
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_min_pd)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm256_min_pd(a: __m256d, b: __m256d) -> __m256d;
```

## `min_ps`

```rust
/// Compares packed single-precision (32-bit) floating-point elements in `a`
/// and `b`, and returns packed minimum values
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_min_ps)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm256_min_ps(a: __m256, b: __m256) -> __m256;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L244).
