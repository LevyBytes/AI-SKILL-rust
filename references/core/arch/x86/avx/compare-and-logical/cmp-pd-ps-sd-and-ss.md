# AVX: compares by predicate with `_mm256_cmp_pd`, `_mm256_cmp_ps`, `_mm_cmp_pd`, `_mm_cmp_ps`, `_mm_cmp_sd` and `_mm_cmp_ss`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cmp_pd`

```rust
/// Compares packed double-precision (64-bit) floating-point
/// elements in `a` and `b` based on the comparison operand
/// specified by `IMM5`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmp_pd)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm_cmp_pd(a: __m128d, b: __m128d, const IMM5: i32) -> __m128d;

/// Compares packed double-precision (64-bit) floating-point
/// elements in `a` and `b` based on the comparison operand
/// specified by `IMM5`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cmp_pd)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm256_cmp_pd(a: __m256d, b: __m256d, const IMM5: i32) -> __m256d;
```

## `cmp_ps`

```rust
/// Compares packed single-precision (32-bit) floating-point
/// elements in `a` and `b` based on the comparison operand
/// specified by `IMM5`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmp_ps)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm_cmp_ps(a: __m128, b: __m128, const IMM5: i32) -> __m128;

/// Compares packed single-precision (32-bit) floating-point
/// elements in `a` and `b` based on the comparison operand
/// specified by `IMM5`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cmp_ps)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm256_cmp_ps(a: __m256, b: __m256, const IMM5: i32) -> __m256;
```

## `cmp_sd`

```rust
/// Compares the lower double-precision (64-bit) floating-point element in
/// `a` and `b` based on the comparison operand specified by `IMM5`,
/// store the result in the lower element of returned vector,
/// and copies the upper element from `a` to the upper element of returned
/// vector.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmp_sd)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm_cmp_sd(a: __m128d, b: __m128d, const IMM5: i32) -> __m128d;
```

## `cmp_ss`

```rust
/// Compares the lower single-precision (32-bit) floating-point element in
/// `a` and `b` based on the comparison operand specified by `IMM5`,
/// store the result in the lower element of returned vector,
/// and copies the upper 3 packed elements from `a` to the upper elements of
/// returned vector.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cmp_ss)
// Stable since 1.27.0
#[target_feature(enable = "avx")]
pub fn _mm_cmp_ss(a: __m128, b: __m128, const IMM5: i32) -> __m128;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L824).
