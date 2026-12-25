# AVX-512F: storing one float under a mask with `store_ss` and `store_sd`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `store_ss`

```rust
/// Store a single-precision (32-bit) floating-point element from a into memory using writemask k. mem_addr
/// must be aligned on a 16-byte boundary or a general-protection exception may be generated.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_mask_store_ss)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub unsafe fn _mm_mask_store_ss(mem_addr: *mut f32, k: __mmask8, a: __m128);
```

## `store_sd`

```rust
/// Store a double-precision (64-bit) floating-point element from a into memory using writemask k. mem_addr
/// must be aligned on a 16-byte boundary or a general-protection exception may be generated.
///
/// [Intel's documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide/#text=_mm_mask_store_sd)
// Stable since 1.89.0
#[target_feature(enable = "avx512f")]
pub unsafe fn _mm_mask_store_sd(mem_addr: *mut f64, k: __mmask8, a: __m128d);
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L37575).
