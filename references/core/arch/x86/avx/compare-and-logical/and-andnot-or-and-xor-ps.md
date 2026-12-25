# AVX: bitwise `_mm256_and_ps`, `_mm256_andnot_ps`, `_mm256_or_ps` and `_mm256_xor_ps`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `and_ps`

```rust
/// Computes the bitwise AND of packed single-precision (32-bit) floating-point
/// elements in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_and_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_and_ps(a: __m256, b: __m256) -> __m256;
```

## `andnot_ps`

```rust
/// Computes the bitwise NOT of packed single-precision (32-bit) floating-point
/// elements in `a`
/// and then AND with `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_andnot_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_andnot_ps(a: __m256, b: __m256) -> __m256;
```

## `or_ps`

```rust
/// Computes the bitwise OR packed single-precision (32-bit) floating-point
/// elements in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_or_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_or_ps(a: __m256, b: __m256) -> __m256;
```

## `xor_ps`

```rust
/// Computes the bitwise XOR of packed single-precision (32-bit) floating-point
/// elements in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_xor_ps)
#[target_feature(enable = "avx")]
pub fn _mm256_xor_ps(a: __m256, b: __m256) -> __m256;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L78).
