# AVX-512 FP16: `set1_ph` and `set_sh`, a vector from one value

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `set1_ph`

```rust
/// Broadcast the half-precision (16-bit) floating-point value a to all elements of dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_set1_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub const fn _mm_set1_ph(a: f16) -> __m128h;

/// Broadcast the half-precision (16-bit) floating-point value a to all elements of dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_set1_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub const fn _mm256_set1_ph(a: f16) -> __m256h;

/// Broadcast the half-precision (16-bit) floating-point value a to all elements of dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_set1_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub const fn _mm512_set1_ph(a: f16) -> __m512h;
```

## `set_sh`

```rust
/// Copy half-precision (16-bit) floating-point elements from a to the lower element of dst and zero
/// the upper 7 elements.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_set_sh)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub const fn _mm_set_sh(a: f16) -> __m128h;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L122).
