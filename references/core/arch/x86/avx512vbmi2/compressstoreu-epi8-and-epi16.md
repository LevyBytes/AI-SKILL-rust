# AVX-512 VBMI2: `compressstoreu_epi8` and `compressstoreu_epi16`, selected elements to memory

AVX-512 VBMI2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `compressstoreu_epi8`

```rust
/// Contiguously store the active 8-bit integers in a (those with their respective bit set in writemask k) to unaligned memory at base_addr.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_compressstoreu_epi8)
// Stable since 1.89.0
#[target_feature(enable = "avx512vbmi2")]
pub unsafe fn _mm512_mask_compressstoreu_epi8(
    base_addr: *mut i8,
    k: __mmask64,
    a: __m512i,
);

/// Contiguously store the active 8-bit integers in a (those with their respective bit set in writemask k) to unaligned memory at base_addr.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_compressstoreu_epi8)
// Stable since 1.89.0
#[target_feature(enable = "avx512vbmi2,avx512vl")]
pub unsafe fn _mm256_mask_compressstoreu_epi8(
    base_addr: *mut i8,
    k: __mmask32,
    a: __m256i,
);

/// Contiguously store the active 8-bit integers in a (those with their respective bit set in writemask k) to unaligned memory at base_addr.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_compressstoreu_epi8)
// Stable since 1.89.0
#[target_feature(enable = "avx512vbmi2,avx512vl")]
pub unsafe fn _mm_mask_compressstoreu_epi8(base_addr: *mut i8, k: __mmask16, a: __m128i);
```

## `compressstoreu_epi16`

```rust
/// Contiguously store the active 16-bit integers in a (those with their respective bit set in writemask k) to unaligned memory at base_addr.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_compressstoreu_epi16)
// Stable since 1.89.0
#[target_feature(enable = "avx512vbmi2")]
pub unsafe fn _mm512_mask_compressstoreu_epi16(
    base_addr: *mut i16,
    k: __mmask32,
    a: __m512i,
);

/// Contiguously store the active 16-bit integers in a (those with their respective bit set in writemask k) to unaligned memory at base_addr.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_compressstoreu_epi16)
// Stable since 1.89.0
#[target_feature(enable = "avx512vbmi2,avx512vl")]
pub unsafe fn _mm256_mask_compressstoreu_epi16(
    base_addr: *mut i16,
    k: __mmask16,
    a: __m256i,
);

/// Contiguously store the active 16-bit integers in a (those with their respective bit set in writemask k) to unaligned memory at base_addr.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_compressstoreu_epi16)
// Stable since 1.89.0
#[target_feature(enable = "avx512vbmi2,avx512vl")]
pub unsafe fn _mm_mask_compressstoreu_epi16(base_addr: *mut i16, k: __mmask8, a: __m128i);
```

Source: [`avx512vbmi2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512vbmi2.rs#L205).
