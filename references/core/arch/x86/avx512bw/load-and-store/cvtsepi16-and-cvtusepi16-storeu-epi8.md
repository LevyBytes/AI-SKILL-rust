# AVX-512BW: `cvtsepi16_storeu_epi8` and `cvtusepi16_storeu_epi8`, saturating masked stores

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtsepi16_storeu_epi8`

```rust
/// Convert packed signed 16-bit integers in a to packed 8-bit integers with signed saturation, and store the active results (those with their respective bit set in writemask k) to unaligned memory at base_addr.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_cvtsepi16_storeu_epi8&expand=1812)
// Stable since 1.89.0
#[target_feature(enable = "avx512bw")]
pub unsafe fn _mm512_mask_cvtsepi16_storeu_epi8(
    mem_addr: *mut i8,
    k: __mmask32,
    a: __m512i,
);

/// Convert packed signed 16-bit integers in a to packed 8-bit integers with signed saturation, and store the active results (those with their respective bit set in writemask k) to unaligned memory at base_addr.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_cvtsepi16_storeu_epi8&expand=1811)
// Stable since 1.89.0
#[target_feature(enable = "avx512bw,avx512vl")]
pub unsafe fn _mm256_mask_cvtsepi16_storeu_epi8(
    mem_addr: *mut i8,
    k: __mmask16,
    a: __m256i,
);

/// Convert packed signed 16-bit integers in a to packed 8-bit integers with signed saturation, and store the active results (those with their respective bit set in writemask k) to unaligned memory at base_addr.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_cvtsepi16_storeu_epi8&expand=1810)
// Stable since 1.89.0
#[target_feature(enable = "avx512bw,avx512vl")]
pub unsafe fn _mm_mask_cvtsepi16_storeu_epi8(mem_addr: *mut i8, k: __mmask8, a: __m128i);
```

## `cvtusepi16_storeu_epi8`

```rust
/// Convert packed unsigned 16-bit integers in a to packed unsigned 8-bit integers with unsigned saturation, and store the active results (those with their respective bit set in writemask k) to unaligned memory at base_addr.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_cvtusepi16_storeu_epi8&expand=2047)
// Stable since 1.89.0
#[target_feature(enable = "avx512bw")]
pub unsafe fn _mm512_mask_cvtusepi16_storeu_epi8(
    mem_addr: *mut i8,
    k: __mmask32,
    a: __m512i,
);

/// Convert packed unsigned 16-bit integers in a to packed unsigned 8-bit integers with unsigned saturation, and store the active results (those with their respective bit set in writemask k) to unaligned memory at base_addr.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_cvtusepi16_storeu_epi8&expand=2046)
// Stable since 1.89.0
#[target_feature(enable = "avx512bw,avx512vl")]
pub unsafe fn _mm256_mask_cvtusepi16_storeu_epi8(
    mem_addr: *mut i8,
    k: __mmask16,
    a: __m256i,
);

/// Convert packed unsigned 16-bit integers in a to packed unsigned 8-bit integers with unsigned saturation, and store the active results (those with their respective bit set in writemask k) to unaligned memory at base_addr.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_cvtusepi16_storeu_epi8&expand=2045)
// Stable since 1.89.0
#[target_feature(enable = "avx512bw,avx512vl")]
pub unsafe fn _mm_mask_cvtusepi16_storeu_epi8(mem_addr: *mut i8, k: __mmask8, a: __m128i);
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L12365).
