# AVX-512F: shifting two joined 128-bit vectors right by whole lanes with `_mm_alignr_epi32` and `_mm_alignr_epi64`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `alignr_epi32`

```rust
/// Concatenate a and b into a 32-byte immediate result, shift the result right by imm8 32-bit elements, and store the low 16 bytes (4 elements) in dst.
///
/// <div class="warning">Only lowest <strong>2 bits</strong> are used from the mask (shift at maximum by 12 bytes)!</div>
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_alignr_epi32&expand=239)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_alignr_epi32(a: __m128i, b: __m128i, const IMM8: i32) -> __m128i;

/// Concatenate a and b into a 32-byte immediate result, shift the result right by imm8 32-bit elements, and store the low 16 bytes (4 elements) in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_alignr_epi32&expand=240)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_mask_alignr_epi32(
    src: __m128i,
    k: __mmask8,
    a: __m128i,
    b: __m128i,
    const IMM8: i32,
) -> __m128i;

/// Concatenate a and b into a 32-byte immediate result, shift the result right by imm8 32-bit elements, and store the low 16 bytes (4 elements) in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_alignr_epi32&expand=241)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_maskz_alignr_epi32(
    k: __mmask8,
    a: __m128i,
    b: __m128i,
    const IMM8: i32,
) -> __m128i;
```

## `alignr_epi64`

```rust
/// Concatenate a and b into a 32-byte immediate result, shift the result right by imm8 64-bit elements, and store the low 16 bytes (2 elements) in dst.
///
/// <div class="warning">Only lowest <strong>bit</strong> is used from the mask (shift at maximum by 8 bytes)!</div>
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_alignr_epi64&expand=248)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_alignr_epi64(a: __m128i, b: __m128i, const IMM8: i32) -> __m128i;

/// Concatenate a and b into a 32-byte immediate result, shift the result right by imm8 64-bit elements, and store the low 16 bytes (2 elements) in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_mask_alignr_epi64&expand=249)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_mask_alignr_epi64(
    src: __m128i,
    k: __mmask8,
    a: __m128i,
    b: __m128i,
    const IMM8: i32,
) -> __m128i;

/// Concatenate a and b into a 32-byte immediate result, shift the result right by imm8 64-bit elements, and store the low 16 bytes (2 elements) in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_maskz_alignr_epi64&expand=250)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm_maskz_alignr_epi64(
    k: __mmask8,
    a: __m128i,
    b: __m128i,
    const IMM8: i32,
) -> __m128i;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L29042).
