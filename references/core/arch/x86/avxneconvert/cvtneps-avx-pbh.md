# AVX-NE-CONVERT: `cvtneps_avx_pbh`, `f32` to BF16

AVX-NE-CONVERT intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `cvtneps_avx_pbh`

```rust
/// Convert packed single precision (32-bit) floating-point elements in a to packed BF16 (16-bit) floating-point
/// elements, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_cvtneps_avx_pbh)
#[target_feature(enable = "avxneconvert")]
pub fn _mm_cvtneps_avx_pbh(a: __m128) -> __m128bh;

/// Convert packed single precision (32-bit) floating-point elements in a to packed BF16 (16-bit) floating-point
/// elements, and store the results in dst.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_cvtneps_avx_pbh)
#[target_feature(enable = "avxneconvert")]
pub fn _mm256_cvtneps_avx_pbh(a: __m256) -> __m128bh;
```

Source: [`avxneconvert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avxneconvert.rs#L162).
