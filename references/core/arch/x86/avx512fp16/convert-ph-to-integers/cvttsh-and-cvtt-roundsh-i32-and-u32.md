# AVX-512 FP16: `cvttsh_i32`, `cvttsh_u32`, `cvtt_roundsh_i32` and `cvtt_roundsh_u32`, one element to an integer with truncation

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `cvttsh_i32`

```rust
/// Convert the lower half-precision (16-bit) floating-point element in a to a 32-bit integer with truncation, and store
/// the result in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvttsh_i32)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_cvttsh_i32(a: __m128h) -> i32;
```

## `cvtt_roundsh_i32`

```rust
/// Convert the lower half-precision (16-bit) floating-point element in a to a 32-bit integer with truncation, and store
/// the result in dst.
///
/// Exceptions can be suppressed by passing `_MM_FROUND_NO_EXC` in the `sae` parameter.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvtt_roundsh_i32)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_cvtt_roundsh_i32(a: __m128h, const SAE: i32) -> i32;
```

## `cvttsh_u32`

```rust
/// Convert the lower half-precision (16-bit) floating-point element in a to a 32-bit unsigned integer with truncation, and store
/// the result in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvttsh_u32)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_cvttsh_u32(a: __m128h) -> u32;
```

## `cvtt_roundsh_u32`

```rust
/// Convert the lower half-precision (16-bit) floating-point element in a to a 32-bit unsigned integer with truncation, and store
/// the result in dst.
///
/// Exceptions can be suppressed by passing `_MM_FROUND_NO_EXC` in the `sae` parameter.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvtt_roundsh_u32)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_cvtt_roundsh_u32(a: __m128h, const SAE: i32) -> u32;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L14939).
