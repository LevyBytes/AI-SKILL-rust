# AVX: bitwise `_mm256_and_pd`, `_mm256_andnot_pd`, `_mm256_or_pd` and `_mm256_xor_pd`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `and_pd`

```rust
/// Computes the bitwise AND of a packed double-precision (64-bit)
/// floating-point elements in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_and_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_and_pd(a: __m256d, b: __m256d) -> __m256d;
```

## `andnot_pd`

```rust
/// Computes the bitwise NOT of packed double-precision (64-bit) floating-point
/// elements in `a`, and then AND with `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_andnot_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_andnot_pd(a: __m256d, b: __m256d) -> __m256d;
```

## `or_pd`

```rust
/// Computes the bitwise OR packed double-precision (64-bit) floating-point
/// elements in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_or_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_or_pd(a: __m256d, b: __m256d) -> __m256d;
```

## `xor_pd`

```rust
/// Computes the bitwise XOR of packed double-precision (64-bit) floating-point
/// elements in `a` and `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_xor_pd)
#[target_feature(enable = "avx")]
pub fn _mm256_xor_pd(a: __m256d, b: __m256d) -> __m256d;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L61).
