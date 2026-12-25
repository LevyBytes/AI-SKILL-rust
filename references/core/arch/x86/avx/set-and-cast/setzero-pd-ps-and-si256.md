# AVX: all-zero vectors with `_mm256_setzero_pd`, `_mm256_setzero_ps` and `_mm256_setzero_si256`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `setzero_pd`

```rust
/// Returns vector of type __m256d with all elements set to zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_setzero_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_setzero_pd() -> __m256d;
```

## `setzero_ps`

```rust
/// Returns vector of type __m256 with all elements set to zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_setzero_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_setzero_ps() -> __m256;
```

## `setzero_si256`

```rust
/// Returns vector of type __m256i with all elements set to zero.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_setzero_si256)
#[target_feature(enable = "avx")]
pub fn _mm256_setzero_si256() -> __m256i;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L2400).
