# AVX-512F: truncating the lowest double-precision float to a 32-bit integer with `cvttsd_i32`, `cvttsd_u32`, `cvtt_roundsd_i32`, `cvtt_roundsd_si32` and `cvtt_roundsd_u32`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvttsd_i32`

```rust
/// Convert the lower double-precision (64-bit) floating-point element in a to a 32-bit integer with truncation, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvttsd_i32&expand=2015)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_cvttsd_i32(a: __m128d) -> i32;
```

## `cvttsd_u32`

```rust
/// Convert the lower double-precision (64-bit) floating-point element in a to an unsigned 32-bit integer with truncation, and store the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvttsd_u32&expand=2020)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_cvttsd_u32(a: __m128d) -> u32;
```

## `cvtt_roundsd_si32`

```rust
/// Convert the lower double-precision (64-bit) floating-point element in a to a 32-bit integer with truncation, and store the result in dst.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtt_roundsd_si32&expand=1930)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_cvtt_roundsd_si32(a: __m128d, const SAE: i32) -> i32;
```

## `cvtt_roundsd_i32`

```rust
/// Convert the lower double-precision (64-bit) floating-point element in a to a 32-bit integer with truncation, and store the result in dst.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtt_roundsd_i32&expand=1928)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_cvtt_roundsd_i32(a: __m128d, const SAE: i32) -> i32;
```

## `cvtt_roundsd_u32`

```rust
/// Convert the lower double-precision (64-bit) floating-point element in a to an unsigned 32-bit integer with truncation, and store the result in dst.\
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=mm_cvtt_roundsd_u32&expand=1932)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub fn _mm_cvtt_roundsd_u32(a: __m128d, const SAE: i32) -> u32;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L43545).
