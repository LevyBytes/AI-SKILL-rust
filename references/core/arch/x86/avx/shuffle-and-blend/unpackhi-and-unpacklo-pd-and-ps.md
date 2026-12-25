# AVX: interleaving floats with `_mm256_unpackhi_pd`, `_mm256_unpackhi_ps`, `_mm256_unpacklo_pd` and `_mm256_unpacklo_ps`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `unpackhi_pd`

```rust
/// Unpacks and interleave double-precision (64-bit) floating-point elements
/// from the high half of each 128-bit lane in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_unpackhi_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_unpackhi_pd(a: __m256d, b: __m256d) -> __m256d;
```

## `unpackhi_ps`

```rust
/// Unpacks and interleave single-precision (32-bit) floating-point elements
/// from the high half of each 128-bit lane in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_unpackhi_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_unpackhi_ps(a: __m256, b: __m256) -> __m256;
```

## `unpacklo_pd`

```rust
/// Unpacks and interleave double-precision (64-bit) floating-point elements
/// from the low half of each 128-bit lane in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_unpacklo_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_unpacklo_pd(a: __m256d, b: __m256d) -> __m256d;
```

## `unpacklo_ps`

```rust
/// Unpacks and interleave single-precision (32-bit) floating-point elements
/// from the low half of each 128-bit lane in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_unpacklo_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_unpacklo_ps(a: __m256, b: __m256) -> __m256;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L2036).
