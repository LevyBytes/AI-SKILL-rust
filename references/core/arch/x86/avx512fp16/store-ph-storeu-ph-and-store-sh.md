# AVX-512 FP16: `store_ph`, `storeu_ph` and `store_sh`

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `store_ph`

```rust
/// Store 128-bits (composed of 8 packed half-precision (16-bit) floating-point elements) from a into memory.
/// The address must be aligned to 16 bytes or a general-protection exception may be generated.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_store_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub const unsafe fn _mm_store_ph(mem_addr: *mut f16, a: __m128h);

/// Store 256-bits (composed of 16 packed half-precision (16-bit) floating-point elements) from a into memory.
/// The address must be aligned to 32 bytes or a general-protection exception may be generated.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_store_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub const unsafe fn _mm256_store_ph(mem_addr: *mut f16, a: __m256h);

/// Store 512-bits (composed of 32 packed half-precision (16-bit) floating-point elements) from a into memory.
/// The address must be aligned to 64 bytes or a general-protection exception may be generated.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_store_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub const unsafe fn _mm512_store_ph(mem_addr: *mut f16, a: __m512h);
```

## `storeu_ph`

```rust
/// Store 128-bits (composed of 8 packed half-precision (16-bit) floating-point elements) from a into memory.
/// The address does not need to be aligned to any particular boundary.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_storeu_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub const unsafe fn _mm_storeu_ph(mem_addr: *mut f16, a: __m128h);

/// Store 256-bits (composed of 16 packed half-precision (16-bit) floating-point elements) from a into memory.
/// The address does not need to be aligned to any particular boundary.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_storeu_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub const unsafe fn _mm256_storeu_ph(mem_addr: *mut f16, a: __m256h);

/// Store 512-bits (composed of 32 packed half-precision (16-bit) floating-point elements) from a into memory.
/// The address does not need to be aligned to any particular boundary.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_storeu_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub const unsafe fn _mm512_storeu_ph(mem_addr: *mut f16, a: __m512h);
```

## `store_sh`

```rust
/// Store the lower half-precision (16-bit) floating-point element from a into memory.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_store_sh)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub const unsafe fn _mm_store_sh(mem_addr: *mut f16, a: __m128h);

/// Store the lower half-precision (16-bit) floating-point element from a into memory using writemask k
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_mask_store_sh)
// Nightly-only: `stdarch_x86_avx512_f16`
#[target_feature(enable = "avx512fp16")]
pub unsafe fn _mm_mask_store_sh(mem_addr: *mut f16, k: __mmask8, a: __m128h);
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L1234).
