# AVX-512F: truncating the lowest single-precision float to a 32-bit integer with `cvttss_i32`, `cvttss_u32`, `cvtt_roundss_i32`, `cvtt_roundss_si32` and `cvtt_roundss_u32`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvttss_i32`

```rust
/// Convert the lower single-precision (32-bit) floating-point element in a to a 32-bit integer with truncation, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvttss_i32&expand=2022)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_cvttss_i32(a: __m128) -> i32;
```

## `cvttss_u32`

```rust
/// Convert the lower single-precision (32-bit) floating-point element in a to an unsigned 32-bit integer with truncation, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvttss_u32&expand=2026)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_cvttss_u32(a: __m128) -> u32;
```

## `cvtt_roundss_si32`

```rust
/// Convert the lower single-precision (32-bit) floating-point element in a to a 32-bit integer with truncation, and store the result in dst.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=mm_cvtt_roundss_si32&expand=1936)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_cvtt_roundss_si32(a: __m128, const SAE: i32) -> i32;
```

## `cvtt_roundss_i32`

```rust
/// Convert the lower single-precision (32-bit) floating-point element in a to a 32-bit integer with truncation, and store the result in dst.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=mm_cvtt_roundss_i32&expand=1934)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_cvtt_roundss_i32(a: __m128, const SAE: i32) -> i32;
```

## `cvtt_roundss_u32`

```rust
/// Convert the lower single-precision (32-bit) floating-point element in a to an unsigned 32-bit integer with truncation, and store the result in dst.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=mm_cvtt_roundss_u32&expand=1938)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_cvtt_roundss_u32(a: __m128, const SAE: i32) -> u32;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L43472).
