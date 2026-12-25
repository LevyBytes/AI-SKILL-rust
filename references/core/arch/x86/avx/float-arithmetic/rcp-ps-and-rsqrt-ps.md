# AVX: approximate reciprocals `_mm256_rcp_ps` and `_mm256_rsqrt_ps`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `rcp_ps`

```rust
/// Computes the approximate reciprocal of packed single-precision (32-bit)
/// floating-point elements in `a`, and returns the results. The maximum
/// relative error for this approximation is less than 1.5*2^-12.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_rcp_ps)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm256_rcp_ps(a: __m256) -> __m256;
```

## `rsqrt_ps`

```rust
/// Computes the approximate reciprocal square root of packed single-precision
/// (32-bit) floating-point elements in `a`, and returns the results.
/// The maximum relative error for this approximation is less than 1.5*2^-12.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_rsqrt_ps)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm256_rsqrt_ps(a: __m256) -> __m256;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L2010).
