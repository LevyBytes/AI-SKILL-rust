# AVX: shuffling two vectors with `_mm256_shuffle_pd` and `_mm256_shuffle_ps`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `shuffle_pd`

```rust
/// Shuffles double-precision (64-bit) floating-point elements within 128-bit
/// lanes using the control in `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_shuffle_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_shuffle_pd(a: __m256d, b: __m256d, const MASK: i32) -> __m256d;
```

## `shuffle_ps`

```rust
/// Shuffles single-precision (32-bit) floating-point elements in `a` within
/// 128-bit lanes using the control in `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_shuffle_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_shuffle_ps(a: __m256, b: __m256, const MASK: i32) -> __m256;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L131).
