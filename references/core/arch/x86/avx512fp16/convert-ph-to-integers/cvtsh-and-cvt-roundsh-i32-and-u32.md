# AVX-512 FP16: `cvtsh_i32`, `cvtsh_u32`, `cvt_roundsh_i32` and `cvt_roundsh_u32`, one element to an integer

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `cvtsh_i32`

```rust
/// Convert the lower half-precision (16-bit) floating-point element in a to a 32-bit integer, and store
/// the result in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvtsh_i32)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_cvtsh_i32(a: __m128h) -> i32;
```

## `cvt_roundsh_i32`

```rust
/// Convert the lower half-precision (16-bit) floating-point element in a to a 32-bit integer, and store
/// the result in dst.
///
/// Rounding is done according to the rounding parameter, which can be one of:
///
/// * [`_MM_FROUND_TO_NEAREST_INT`] | [`_MM_FROUND_NO_EXC`] : round to nearest and suppress exceptions
/// * [`_MM_FROUND_TO_NEG_INF`] | [`_MM_FROUND_NO_EXC`] : round down and suppress exceptions
/// * [`_MM_FROUND_TO_POS_INF`] | [`_MM_FROUND_NO_EXC`] : round up and suppress exceptions
/// * [`_MM_FROUND_TO_ZERO`] | [`_MM_FROUND_NO_EXC`] : truncate and suppress exceptions
/// * [`_MM_FROUND_CUR_DIRECTION`] : use `MXCSR.RC` - see [`_MM_SET_ROUNDING_MODE`]
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvt_roundsh_i32)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_cvt_roundsh_i32(a: __m128h, const ROUNDING: i32) -> i32;
```

## `cvtsh_u32`

```rust
/// Convert the lower half-precision (16-bit) floating-point element in a to a 32-bit unsigned integer, and store
/// the result in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvtsh_u32)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_cvtsh_u32(a: __m128h) -> u32;
```

## `cvt_roundsh_u32`

```rust
/// Convert the lower half-precision (16-bit) floating-point element in a to a 32-bit unsigned integer, and store
/// the result in dst.
///
/// Exceptions can be suppressed by passing [`_MM_FROUND_NO_EXC`] in the sae parameter.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvt_roundsh_u32)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_cvt_roundsh_u32(a: __m128h, const SAE: i32) -> u32;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L14517).
