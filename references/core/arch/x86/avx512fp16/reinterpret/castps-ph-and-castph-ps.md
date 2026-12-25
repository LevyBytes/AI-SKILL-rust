# AVX-512 FP16: `castps_ph` and `castph_ps`

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `castps_ph`

```rust
/// Cast vector of type `__m128` to type `__m128h`. This intrinsic is only used for compilation and
/// does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_castps_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub fn _mm_castps_ph(a: __m128) -> __m128h;

/// Cast vector of type `__m256` to type `__m256h`. This intrinsic is only used for compilation and
/// does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_castps_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub fn _mm256_castps_ph(a: __m256) -> __m256h;

/// Cast vector of type `__m512` to type `__m512h`. This intrinsic is only used for compilation and
/// does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_castps_ph)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_castps_ph(a: __m512) -> __m512h;
```

## `castph_ps`

```rust
/// Cast vector of type `__m128h` to type `__m128`. This intrinsic is only used for compilation and
/// does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_castph_ps)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub fn _mm_castph_ps(a: __m128h) -> __m128;

/// Cast vector of type `__m256h` to type `__m256`. This intrinsic is only used for compilation and
/// does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_castph_ps)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub fn _mm256_castph_ps(a: __m256h) -> __m256;

/// Cast vector of type `__m512h` to type `__m512`. This intrinsic is only used for compilation and
/// does not generate any instructions, thus it has zero latency.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_castph_ps)
// Stable since 1.94.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub fn _mm512_castph_ps(a: __m512h) -> __m512;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L400).
