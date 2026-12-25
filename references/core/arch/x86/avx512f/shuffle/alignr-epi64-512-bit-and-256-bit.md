# AVX-512F: shifting two joined 512-bit or 256-bit vectors right by whole 64-bit lanes with `alignr_epi64`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `alignr_epi64`

```rust
/// Concatenate a and b into a 128-byte immediate result, shift the result right by imm8 64-bit elements, and store the low 64 bytes (8 elements) in dst.
///
/// <div class="warning">Only lowest <strong>3 bits</strong> are used from the mask (shift at maximum by 56 bytes)!</div>
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_alignr_epi64&expand=254)
#[target_feature(enable = "avx512f")]
pub fn _mm512_alignr_epi64(a: __m512i, b: __m512i, const IMM8: i32) -> __m512i;

/// Concatenate a and b into a 128-byte immediate result, shift the result right by imm8 64-bit elements, and store the low 64 bytes (8 elements) in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_alignr_epi64&expand=255)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_alignr_epi64(
    src: __m512i,
    k: __mmask8,
    a: __m512i,
    b: __m512i,
    const IMM8: i32,
) -> __m512i;

/// Concatenate a and b into a 128-byte immediate result, shift the result right by imm8 64-bit elements, and stores the low 64 bytes (8 elements) in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_alignr_epi64&expand=256)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_alignr_epi64(
    k: __mmask8,
    a: __m512i,
    b: __m512i,
    const IMM8: i32,
) -> __m512i;

/// Concatenate a and b into a 64-byte immediate result, shift the result right by imm8 64-bit elements, and store the low 32 bytes (4 elements) in dst.
///
/// <div class="warning">Only lowest <strong>2 bits</strong> are used from the mask (shift at maximum by 24 bytes)!</div>
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_alignr_epi64&expand=251)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_alignr_epi64(a: __m256i, b: __m256i, const IMM8: i32) -> __m256i;
```

```rust
/// Concatenate a and b into a 64-byte immediate result, shift the result right by imm8 64-bit elements, and store the low 32 bytes (4 elements) in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_alignr_epi64&expand=252)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_alignr_epi64(
    src: __m256i,
    k: __mmask8,
    a: __m256i,
    b: __m256i,
    const IMM8: i32,
) -> __m256i;

/// Concatenate a and b into a 64-byte immediate result, shift the result right by imm8 64-bit elements, and store the low 32 bytes (4 elements) in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_alignr_epi64&expand=253)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_alignr_epi64(
    k: __mmask8,
    a: __m256i,
    b: __m256i,
    const IMM8: i32,
) -> __m256i;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L29113).
