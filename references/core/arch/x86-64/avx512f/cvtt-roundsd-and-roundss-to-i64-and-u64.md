# AVX-512F: truncating with an `SAE` argument, `_mm_cvtt_roundsd_si64`, `_mm_cvtt_roundsd_i64`, `_mm_cvtt_roundsd_u64`, `_mm_cvtt_roundss_si64`, `_mm_cvtt_roundss_i64` and `_mm_cvtt_roundss_u64`

AVX-512F intrinsics, `std::arch::x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `cvtt_roundsd_si64`

```rust
/// Convert the lower double-precision (64-bit) floating-point element in a to a 64-bit integer with truncation, and store the result in dst.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtt_roundsd_si64&expand=1931)
#[target_feature(enable = "avx512f")]
pub fn _mm_cvtt_roundsd_si64(a: __m128d, const SAE: i32) -> i64;
```

## `cvtt_roundsd_i64`

```rust
/// Convert the lower double-precision (64-bit) floating-point element in a to a 64-bit integer with truncation, and store the result in dst.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtt_roundsd_i64&expand=1929)
#[target_feature(enable = "avx512f")]
pub fn _mm_cvtt_roundsd_i64(a: __m128d, const SAE: i32) -> i64;
```

## `cvtt_roundsd_u64`

```rust
/// Convert the lower double-precision (64-bit) floating-point element in a to an unsigned 64-bit integer with truncation, and store the result in dst.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtt_roundsd_u64&expand=1933)
#[target_feature(enable = "avx512f")]
pub fn _mm_cvtt_roundsd_u64(a: __m128d, const SAE: i32) -> u64;
```

## `cvtt_roundss_si64`

```rust
/// Convert the lower single-precision (32-bit) floating-point element in a to a 64-bit integer with truncation, and store the result in dst.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtt_roundss_si64&expand=1937)
#[target_feature(enable = "avx512f")]
pub fn _mm_cvtt_roundss_si64(a: __m128, const SAE: i32) -> i64;
```

## `cvtt_roundss_i64`

```rust
/// Convert the lower single-precision (32-bit) floating-point element in a to a 64-bit integer with truncation, and store the result in dst.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtt_roundss_i64&expand=1935)
#[target_feature(enable = "avx512f")]
pub fn _mm_cvtt_roundss_i64(a: __m128, const SAE: i32) -> i64;
```

## `cvtt_roundss_u64`

```rust
/// Convert the lower single-precision (32-bit) floating-point element in a to an unsigned 64-bit integer with truncation, and store the result in dst.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtt_roundss_u64&expand=1939)
#[target_feature(enable = "avx512f")]
pub fn _mm_cvtt_roundss_u64(a: __m128, const SAE: i32) -> u64;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/avx512f.rs#L436).
