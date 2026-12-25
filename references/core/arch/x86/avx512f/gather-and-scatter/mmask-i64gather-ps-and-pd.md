# AVX-512F: masked gathers of packed floats by 64-bit index into 256-bit and 128-bit vectors with `mmask_i64gather_ps` and `mmask_i64gather_pd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `mmask_i64gather_ps`

```rust
/// Loads 4 single-precision (32-bit) floating-point elements from memory starting at location base_addr
/// at packed 32-bit integer indices stored in vindex scaled by scale using writemask k (elements are copied
/// from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_mmask_i64gather_ps)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub unsafe fn _mm256_mmask_i64gather_ps(
    src: __m128,
    k: __mmask8,
    vindex: __m256i,
    base_addr: *const f32,
    const SCALE: i32,
) -> __m128;

/// Loads 2 single-precision (32-bit) floating-point elements from memory starting at location base_addr
/// at packed 64-bit integer indices stored in vindex scaled by scale using writemask k (elements are copied
/// from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_mmask_i64gather_ps)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub unsafe fn _mm_mmask_i64gather_ps(
    src: __m128,
    k: __mmask8,
    vindex: __m128i,
    base_addr: *const f32,
    const SCALE: i32,
) -> __m128;
```

## `mmask_i64gather_pd`

```rust
/// Loads 4 double-precision (64-bit) floating-point elements from memory starting at location base_addr
/// at packed 32-bit integer indices stored in vindex scaled by scale using writemask k (elements are copied
/// from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_mmask_i64gather_pd)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub unsafe fn _mm256_mmask_i64gather_pd(
    src: __m256d,
    k: __mmask8,
    vindex: __m256i,
    base_addr: *const f64,
    const SCALE: i32,
) -> __m256d;

/// Loads 2 double-precision (64-bit) floating-point elements from memory starting at location base_addr
/// at packed 64-bit integer indices stored in vindex scaled by scale using writemask k (elements are copied
/// from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_mmask_i64gather_pd)
// Stable since 1.89.0
#[target_feature(enable = "avx512f,avx512vl")]
pub unsafe fn _mm_mmask_i64gather_pd(
    src: __m128d,
    k: __mmask8,
    vindex: __m128i,
    base_addr: *const f64,
    const SCALE: i32,
) -> __m128d;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L18417).
