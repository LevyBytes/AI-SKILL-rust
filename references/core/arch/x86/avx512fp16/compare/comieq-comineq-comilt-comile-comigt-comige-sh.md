# AVX-512 FP16: `comieq_sh`, `comineq_sh`, `comilt_sh`, `comile_sh`, `comigt_sh` and `comige_sh`

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `comieq_sh`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b for equality, and return
/// the boolean result (0 or 1).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_comieq_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_comieq_sh(a: __m128h, b: __m128h) -> i32;
```

## `comineq_sh`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b for not-equal, and return
/// the boolean result (0 or 1).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_comineq_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_comineq_sh(a: __m128h, b: __m128h) -> i32;
```

## `comilt_sh`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b for less-than, and return
/// the boolean result (0 or 1).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_comilt_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_comilt_sh(a: __m128h, b: __m128h) -> i32;
```

## `comile_sh`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b for less-than-or-equal, and
/// return the boolean result (0 or 1).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_comile_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_comile_sh(a: __m128h, b: __m128h) -> i32;
```

## `comigt_sh`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b for greater-than, and return
/// the boolean result (0 or 1).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_comigt_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_comigt_sh(a: __m128h, b: __m128h) -> i32;
```

## `comige_sh`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b for greater-than-or-equal,
/// and return the boolean result (0 or 1).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_comige_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_comige_sh(a: __m128h, b: __m128h) -> i32;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L926).
