# AVX-512F: truncating the lowest float with `_mm_cvttsd_i64`, `_mm_cvttss_i64`, `_mm_cvttsd_u64` and `_mm_cvttss_u64`

AVX-512F intrinsics, `std::arch::x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `cvttsd_i64`

```rust
/// Convert the lower double-precision (64-bit) floating-point element in a to a 64-bit integer with truncation, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvttsd_i64&expand=2016)
#[target_feature(enable = "avx512f")]
pub fn _mm_cvttsd_i64(a: __m128d) -> i64;
```

## `cvttss_i64`

```rust
/// Convert the lower single-precision (32-bit) floating-point element in a to a 64-bit integer with truncation, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=#text=_mm_cvttss_i64&expand=2023)
#[target_feature(enable = "avx512f")]
pub fn _mm_cvttss_i64(a: __m128) -> i64;
```

## `cvttsd_u64`

```rust
/// Convert the lower double-precision (64-bit) floating-point element in a to an unsigned 64-bit integer with truncation, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvttsd_u64&expand=2021)
#[target_feature(enable = "avx512f")]
pub fn _mm_cvttsd_u64(a: __m128d) -> u64;
```

## `cvttss_u64`

```rust
/// Convert the lower single-precision (32-bit) floating-point element in a to an unsigned 64-bit integer with truncation, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvttss_u64&expand=2027)
#[target_feature(enable = "avx512f")]
pub fn _mm_cvttss_u64(a: __m128) -> u64;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/avx512f.rs#L120).
