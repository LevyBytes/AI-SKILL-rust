# AVX-512DQ: `broadcast_f32x2`, a pair of `f32` repeated

AVX-512DQ intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `broadcast_f32x2`

```rust
/// Broadcasts the lower 2 packed single-precision (32-bit) floating-point elements from a to all
/// elements of dst.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_broadcast_f32x2&ig_expand=509)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq,avx512vl")]
pub fn _mm256_broadcast_f32x2(a: __m128) -> __m256;

/// Broadcasts the lower 2 packed single-precision (32-bit) floating-point elements from a to all
/// elements of dst using writemask k (elements are copied from src if the corresponding bit is not set).
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_broadcast_f32x2&ig_expand=510)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq,avx512vl")]
pub fn _mm256_mask_broadcast_f32x2(src: __m256, k: __mmask8, a: __m128) -> __m256;

/// Broadcasts the lower 2 packed single-precision (32-bit) floating-point elements from a to all
/// elements of dst using zeromask k (elements are zeroed out if the corresponding bit is not set).
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_broadcast_f32x2&ig_expand=511)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq,avx512vl")]
pub fn _mm256_maskz_broadcast_f32x2(k: __mmask8, a: __m128) -> __m256;

/// Broadcasts the lower 2 packed single-precision (32-bit) floating-point elements from a to all
/// elements of dst.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_broadcast_f32x2&ig_expand=512)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq")]
pub fn _mm512_broadcast_f32x2(a: __m128) -> __m512;

/// Broadcasts the lower 2 packed single-precision (32-bit) floating-point elements from a to all
/// elements of dst using writemask k (elements are copied from src if the corresponding bit is not set).
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_broadcast_f32x2&ig_expand=513)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq")]
pub fn _mm512_mask_broadcast_f32x2(src: __m512, k: __mmask16, a: __m128) -> __m512;
```

```rust
/// Broadcasts the lower 2 packed single-precision (32-bit) floating-point elements from a to all
/// elements of dst using zeromask k (elements are zeroed out if the corresponding bit is not set).
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_broadcast_f32x2&ig_expand=514)
// Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512dq")]
pub fn _mm512_maskz_broadcast_f32x2(k: __mmask16, a: __m128) -> __m512;
```

Source: [`avx512dq.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512dq.rs#L942).
