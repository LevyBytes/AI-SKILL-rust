# AVX-512 FP16: `load_ph`, `loadu_ph` and `load_sh`

AVX-512 FP16 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.94.0 unless an entry says otherwise.

## `load_ph`

```rust
/// Load 128-bits (composed of 8 packed half-precision (16-bit) floating-point elements) from memory into
/// a new vector. The address must be aligned to 16 bytes or a general-protection exception may be generated.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_load_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub const unsafe fn _mm_load_ph(mem_addr: *const f16) -> __m128h;

/// Load 256-bits (composed of 16 packed half-precision (16-bit) floating-point elements) from memory into
/// a new vector. The address must be aligned to 32 bytes or a general-protection exception may be generated.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_load_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub const unsafe fn _mm256_load_ph(mem_addr: *const f16) -> __m256h;

/// Load 512-bits (composed of 32 packed half-precision (16-bit) floating-point elements) from memory into
/// a new vector. The address must be aligned to 64 bytes or a general-protection exception may be generated.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_load_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub const unsafe fn _mm512_load_ph(mem_addr: *const f16) -> __m512h;
```

## `loadu_ph`

```rust
/// Load 128-bits (composed of 8 packed half-precision (16-bit) floating-point elements) from memory into
/// a new vector. The address does not need to be aligned to any particular boundary.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_loadu_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub const unsafe fn _mm_loadu_ph(mem_addr: *const f16) -> __m128h;

/// Load 256-bits (composed of 16 packed half-precision (16-bit) floating-point elements) from memory into
/// a new vector. The address does not need to be aligned to any particular boundary.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm256_loadu_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16,avx512vl")]
pub const unsafe fn _mm256_loadu_ph(mem_addr: *const f16) -> __m256h;

/// Load 512-bits (composed of 32 packed half-precision (16-bit) floating-point elements) from memory into
/// a new vector. The address does not need to be aligned to any particular boundary.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm512_loadu_ph)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub const unsafe fn _mm512_loadu_ph(mem_addr: *const f16) -> __m512h;
```

## `load_sh`

```rust
/// Load a half-precision (16-bit) floating-point element from memory into the lower element of a new vector,
/// and zero the upper elements
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_load_sh)
// Nightly-only: `stdarch_x86_avx512_f16`; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "avx512fp16")]
pub const unsafe fn _mm_load_sh(mem_addr: *const f16) -> __m128h;

/// Load a half-precision (16-bit) floating-point element from memory into the lower element of a new vector
/// using writemask k (the element is copied from src when mask bit 0 is not set), and zero the upper elements.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_mask_load_sh)
// Nightly-only: `stdarch_x86_avx512_f16`
#[target_feature(enable = "avx512fp16")]
pub unsafe fn _mm_mask_load_sh(src: __m128h, k: __mmask8, mem_addr: *const f16) -> __m128h;

/// Load a half-precision (16-bit) floating-point element from memory into the lower element of a new vector
/// using zeromask k (the element is zeroed out when mask bit 0 is not set), and zero the upper elements.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_maskz_load_sh)
// Nightly-only: `stdarch_x86_avx512_f16`
#[target_feature(enable = "avx512fp16")]
pub unsafe fn _mm_maskz_load_sh(k: __mmask8, mem_addr: *const f16) -> __m128h;
```

Source: [`avx512fp16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512fp16.rs#L1059).
