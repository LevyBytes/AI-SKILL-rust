# AVX-NE-CONVERT: `bcstnebf16_ps`, `cvtneebf16_ps` and `cvtneobf16_ps`, BF16 in memory to `f32`

AVX-NE-CONVERT intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `bcstnebf16_ps`

```rust
/// Convert scalar BF16 (16-bit) floating point element stored at memory locations starting at location
/// a to single precision (32-bit) floating-point, broadcast it to packed single precision (32-bit)
/// floating-point elements, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_bcstnebf16_ps)
// Nightly-only: `stdarch_x86_avx512_bf16`
#[target_feature(enable = "avxneconvert")]
pub unsafe fn _mm_bcstnebf16_ps(a: *const bf16) -> __m128;

/// Convert scalar BF16 (16-bit) floating point element stored at memory locations starting at location
/// a to single precision (32-bit) floating-point, broadcast it to packed single precision (32-bit) floating-point
/// elements, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_bcstnebf16_ps)
// Nightly-only: `stdarch_x86_avx512_bf16`
#[target_feature(enable = "avxneconvert")]
pub unsafe fn _mm256_bcstnebf16_ps(a: *const bf16) -> __m256;
```

## `cvtneebf16_ps`

```rust
/// Convert packed BF16 (16-bit) floating-point even-indexed elements stored at memory locations starting at
/// location a to single precision (32-bit) floating-point elements, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvtneebf16_ps)
#[target_feature(enable = "avxneconvert")]
pub unsafe fn _mm_cvtneebf16_ps(a: *const __m128bh) -> __m128;

/// Convert packed BF16 (16-bit) floating-point even-indexed elements stored at memory locations starting at
/// location a to single precision (32-bit) floating-point elements, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_cvtneebf16_ps)
#[target_feature(enable = "avxneconvert")]
pub unsafe fn _mm256_cvtneebf16_ps(a: *const __m256bh) -> __m256;
```

## `cvtneobf16_ps`

```rust
/// Convert packed BF16 (16-bit) floating-point odd-indexed elements stored at memory locations starting at
/// location a to single precision (32-bit) floating-point elements, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvtneobf16_ps)
#[target_feature(enable = "avxneconvert")]
pub unsafe fn _mm_cvtneobf16_ps(a: *const __m128bh) -> __m128;

/// Convert packed BF16 (16-bit) floating-point odd-indexed elements stored at memory locations starting at
/// location a to single precision (32-bit) floating-point elements, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_cvtneobf16_ps)
#[target_feature(enable = "avxneconvert")]
pub unsafe fn _mm256_cvtneobf16_ps(a: *const __m256bh) -> __m256;
```

Source: [`avxneconvert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avxneconvert.rs#L15).
