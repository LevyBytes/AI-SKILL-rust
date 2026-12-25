# AVX-NE-CONVERT: `bcstnesh_ps`, `cvtneeph_ps` and `cvtneoph_ps`, half precision in memory to `f32`

AVX-NE-CONVERT intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `bcstnesh_ps`

```rust
/// Convert scalar half-precision (16-bit) floating-point element stored at memory locations starting
/// at location a to a single-precision (32-bit) floating-point, broadcast it to packed single-precision
/// (32-bit) floating-point elements, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_bcstnesh_ps)
// Nightly-only: `stdarch_x86_avx512_f16`
#[target_feature(enable = "avxneconvert")]
pub unsafe fn _mm_bcstnesh_ps(a: *const f16) -> __m128;

/// Convert scalar half-precision (16-bit) floating-point element stored at memory locations starting
/// at location a to a single-precision (32-bit) floating-point, broadcast it to packed single-precision
/// (32-bit) floating-point elements, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_bcstnesh_ps)
// Nightly-only: `stdarch_x86_avx512_f16`
#[target_feature(enable = "avxneconvert")]
pub unsafe fn _mm256_bcstnesh_ps(a: *const f16) -> __m256;
```

## `cvtneeph_ps`

```rust
/// Convert packed half-precision (16-bit) floating-point even-indexed elements stored at memory locations starting at
/// location a to single precision (32-bit) floating-point elements, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvtneeph_ps)
// Stable since 1.94.0
#[target_feature(enable = "avxneconvert")]
pub unsafe fn _mm_cvtneeph_ps(a: *const __m128h) -> __m128;

/// Convert packed half-precision (16-bit) floating-point even-indexed elements stored at memory locations starting at
/// location a to single precision (32-bit) floating-point elements, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_cvtneeph_ps)
// Stable since 1.94.0
#[target_feature(enable = "avxneconvert")]
pub unsafe fn _mm256_cvtneeph_ps(a: *const __m256h) -> __m256;
```

## `cvtneoph_ps`

```rust
/// Convert packed half-precision (16-bit) floating-point odd-indexed elements stored at memory locations starting at
/// location a to single precision (32-bit) floating-point elements, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvtneoph_ps)
// Stable since 1.94.0
#[target_feature(enable = "avxneconvert")]
pub unsafe fn _mm_cvtneoph_ps(a: *const __m128h) -> __m128;

/// Convert packed half-precision (16-bit) floating-point odd-indexed elements stored at memory locations starting at
/// location a to single precision (32-bit) floating-point elements, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_cvtneoph_ps)
// Stable since 1.94.0
#[target_feature(enable = "avxneconvert")]
pub unsafe fn _mm256_cvtneoph_ps(a: *const __m256h) -> __m256;
```

Source: [`avxneconvert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avxneconvert.rs#L41).
