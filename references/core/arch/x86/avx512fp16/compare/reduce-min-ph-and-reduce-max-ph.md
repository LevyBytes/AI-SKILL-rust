# AVX-512 FP16: `reduce_min_ph` and `reduce_max_ph`, extreme of all half-precision elements

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `reduce_min_ph`

```rust
/// Reduce the packed half-precision (16-bit) floating-point elements in a by minimum. Returns the
/// minimum of all elements in a.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_reduce_min_ph)
// Nightly-only: `stdarch_x86_avx512_f16`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm_reduce_min_ph(a: __m128h) -> f16;

/// Reduce the packed half-precision (16-bit) floating-point elements in a by minimum. Returns the
/// minimum of all elements in a.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_reduce_min_ph)
// Nightly-only: `stdarch_x86_avx512_f16`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm256_reduce_min_ph(a: __m256h) -> f16;

/// Reduce the packed half-precision (16-bit) floating-point elements in a by minimum. Returns the
/// minimum of all elements in a.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_reduce_min_ph)
// Nightly-only: `stdarch_x86_avx512_f16`
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_reduce_min_ph(a: __m512h) -> f16;
```

## `reduce_max_ph`

```rust
/// Reduce the packed half-precision (16-bit) floating-point elements in a by maximum. Returns the
/// maximum of all elements in a.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_reduce_max_ph)
// Nightly-only: `stdarch_x86_avx512_f16`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm_reduce_max_ph(a: __m128h) -> f16;

/// Reduce the packed half-precision (16-bit) floating-point elements in a by maximum. Returns the
/// maximum of all elements in a.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_reduce_max_ph)
// Nightly-only: `stdarch_x86_avx512_f16`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub fn _mm256_reduce_max_ph(a: __m256h) -> f16;

/// Reduce the packed half-precision (16-bit) floating-point elements in a by maximum. Returns the
/// maximum of all elements in a.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_reduce_max_ph)
// Nightly-only: `stdarch_x86_avx512_f16`
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_reduce_max_ph(a: __m512h) -> f16;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L11369).
