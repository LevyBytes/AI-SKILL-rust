# AVX-512F: loading one float under a mask with `load_ss` and `load_sd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `load_ss`

```rust
/// Load a single-precision (32-bit) floating-point element from memory into the lower element of dst
/// using writemask k (the element is copied from src when mask bit 0 is not set), and set the upper
/// 3 packed elements of dst to zero. mem_addr must be aligned on a 16-byte boundary or a general-protection
/// exception may be generated.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_mask_load_ss)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub unsafe fn _mm_mask_load_ss(src: __m128, k: __mmask8, mem_addr: *const f32) -> __m128;

/// Load a single-precision (32-bit) floating-point element from memory into the lower element of dst
/// using zeromask k (the element is zeroed out when mask bit 0 is not set), and set the upper 3 packed
/// elements of dst to zero. mem_addr must be aligned on a 16-byte boundary or a general-protection
/// exception may be generated.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_maskz_load_ss)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub unsafe fn _mm_maskz_load_ss(k: __mmask8, mem_addr: *const f32) -> __m128;
```

## `load_sd`

```rust
/// Load a double-precision (64-bit) floating-point element from memory into the lower element of dst
/// using writemask k (the element is copied from src when mask bit 0 is not set), and set the upper
/// element of dst to zero. mem_addr must be aligned on a 16-byte boundary or a general-protection
/// exception may be generated.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_mask_load_sd)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub unsafe fn _mm_mask_load_sd(src: __m128d, k: __mmask8, mem_addr: *const f64) -> __m128d;

/// Load a double-precision (64-bit) floating-point element from memory into the lower element of dst
/// using zeromask k (the element is zeroed out when mask bit 0 is not set), and set the upper element
/// of dst to zero. mem_addr must be aligned on a 16-byte boundary or a general-protection exception
/// may be generated.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_maskz_load_sd)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub unsafe fn _mm_maskz_load_sd(k: __mmask8, mem_addr: *const f64) -> __m128d;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L37153).
