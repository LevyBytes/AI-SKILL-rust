# AVX-512 FP16: truncating `f16` with `_mm_cvttsh_i64`, `_mm_cvttsh_u64`, `_mm_cvtt_roundsh_i64` and `_mm_cvtt_roundsh_u64`

AVX-512 FP16 intrinsics, `std::arch::x86_64`. Stable since 1.94.0.

## `cvttsh_i64`

```rust
/// Convert the lower half-precision (16-bit) floating-point element in a to a 64-bit integer with truncation,
/// and store the result in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvttsh_i64)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_cvttsh_i64(a: __m128h) -> i64;
```

## `cvttsh_u64`

```rust
/// Convert the lower half-precision (16-bit) floating-point element in a to a 64-bit unsigned integer with truncation,
/// and store the result in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvttsh_u64)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_cvttsh_u64(a: __m128h) -> u64;
```

## `cvtt_roundsh_i64`

```rust
/// Convert the lower half-precision (16-bit) floating-point element in a to a 64-bit integer with truncation,
/// and store the result in dst.
///
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvtt_roundsh_i64)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_cvtt_roundsh_i64(a: __m128h, const SAE: i32) -> i64;
```

## `cvtt_roundsh_u64`

```rust
/// Convert the lower half-precision (16-bit) floating-point element in a to a 64-bit unsigned integer with truncation,
/// and store the result in dst.
///
/// Exceptions can be suppressed by passing _MM_FROUND_NO_EXC in the sae parameter.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvtt_roundsh_u64)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_cvtt_roundsh_u64(a: __m128h, const SAE: i32) -> u64;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/avx512fp16.rs#L161).
