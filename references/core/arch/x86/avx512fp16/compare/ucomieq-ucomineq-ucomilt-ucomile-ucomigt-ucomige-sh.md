# AVX-512 FP16: `ucomieq_sh`, `ucomineq_sh`, `ucomilt_sh`, `ucomile_sh`, `ucomigt_sh` and `ucomige_sh`

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `ucomieq_sh`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b for equality, and
/// return the boolean result (0 or 1). This instruction will not signal an exception for QNaNs.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_ucomieq_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_ucomieq_sh(a: __m128h, b: __m128h) -> i32;
```

## `ucomineq_sh`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b for not-equal, and return
/// the boolean result (0 or 1). This instruction will not signal an exception for QNaNs.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_ucomineq_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_ucomineq_sh(a: __m128h, b: __m128h) -> i32;
```

## `ucomilt_sh`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b for less-than, and return
/// the boolean result (0 or 1). This instruction will not signal an exception for QNaNs.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_ucomilt_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_ucomilt_sh(a: __m128h, b: __m128h) -> i32;
```

## `ucomile_sh`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b for less-than-or-equal, and
/// return the boolean result (0 or 1). This instruction will not signal an exception for QNaNs.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_ucomile_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_ucomile_sh(a: __m128h, b: __m128h) -> i32;
```

## `ucomigt_sh`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b for greater-than, and return
/// the boolean result (0 or 1). This instruction will not signal an exception for QNaNs.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_ucomigt_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_ucomigt_sh(a: __m128h, b: __m128h) -> i32;
```

## `ucomige_sh`

```rust
/// Compare the lower half-precision (16-bit) floating-point elements in a and b for greater-than-or-equal,
/// and return the boolean result (0 or 1). This instruction will not signal an exception for QNaNs.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_ucomige_sh)
#[target_feature(enable = "avx512fp16")]
pub fn _mm_ucomige_sh(a: __m128h, b: __m128h) -> i32;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L992).
