# AVX: reading the first element with `_mm256_cvtsd_f64`, `_mm256_cvtss_f32` and `_mm256_cvtsi256_si32`

AVX intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtsd_f64`

```rust
/// Returns the first element of the input vector of `[4 x double]`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtsd_f64)
#[target_feature(enable = "avx")]
pub fn _mm256_cvtsd_f64(a: __m256d) -> f64;
```

## `cvtss_f32`

```rust
/// Returns the first element of the input vector of `[8 x float]`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtss_f32)
#[target_feature(enable = "avx")]
pub fn _mm256_cvtss_f32(a: __m256) -> f32;
```

## `cvtsi256_si32`

```rust
/// Returns the first element of the input vector of `[8 x i32]`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_cvtsi256_si32)
#[target_feature(enable = "avx")]
pub fn _mm256_cvtsi256_si32(a: __m256i) -> i32;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L980).
