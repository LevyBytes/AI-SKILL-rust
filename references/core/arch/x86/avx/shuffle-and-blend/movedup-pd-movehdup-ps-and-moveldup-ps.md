# AVX: duplicating lanes with `_mm256_movedup_pd`, `_mm256_movehdup_ps` and `_mm256_moveldup_ps`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `movedup_pd`

```rust
/// Duplicate even-indexed double-precision (64-bit) floating-point elements
/// from `a`, and returns the results.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_movedup_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_movedup_pd(a: __m256d) -> __m256d;
```

## `movehdup_ps`

```rust
/// Duplicate odd-indexed single-precision (32-bit) floating-point elements
/// from `a`, and returns the results.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_movehdup_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_movehdup_ps(a: __m256) -> __m256;
```

## `moveldup_ps`

```rust
/// Duplicate even-indexed single-precision (32-bit) floating-point elements
/// from `a`, and returns the results.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_moveldup_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_moveldup_ps(a: __m256) -> __m256;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L1897).
