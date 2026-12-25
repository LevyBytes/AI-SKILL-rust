# AVX: rearranging one vector by an immediate with `_mm256_permute_pd` and `_mm256_permute_ps`, and the 128-bit forms

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `permute_pd`

```rust
/// Shuffles double-precision (64-bit) floating-point elements in `a`
/// within 128-bit lanes using the control in `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_permute_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_permute_pd(a: __m256d, const IMM4: i32) -> __m256d;

/// Shuffles double-precision (64-bit) floating-point elements in `a`
/// using the control in `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_permute_pd)
#[target_feature(enable = "avx")]
pub fn _mm_permute_pd(a: __m128d, const IMM2: i32) -> __m128d;
```

## `permute_ps`

```rust
/// Shuffles single-precision (32-bit) floating-point elements in `a`
/// within 128-bit lanes using the control in `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_permute_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_permute_ps(a: __m256, const IMM8: i32) -> __m256;

/// Shuffles single-precision (32-bit) floating-point elements in `a`
/// using the control in `imm8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_permute_ps)
#[target_feature(enable = "avx")]
pub fn _mm_permute_ps(a: __m128, const IMM8: i32) -> __m128;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L1241).
