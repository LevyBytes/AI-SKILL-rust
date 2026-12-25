# AVX-512F: putting a 256-bit half into a vector with `inserti64x4` and `insertf64x4`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `inserti64x4`

```rust
/// Copy a to dst, then insert 256 bits (composed of 4 packed 64-bit integers) from b into dst at the location specified by imm8.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_inserti64x4&expand=3186)
#[target_feature(enable = "avx512f")]
pub fn _mm512_inserti64x4(a: __m512i, b: __m256i, const IMM8: i32) -> __m512i;

/// Copy a to tmp, then insert 256 bits (composed of 4 packed 64-bit integers) from b into tmp at the location specified by imm8. Store tmp to dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_inserti64x4&expand=3187)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_inserti64x4(
    src: __m512i,
    k: __mmask8,
    a: __m512i,
    b: __m256i,
    const IMM8: i32,
) -> __m512i;

/// Copy a to tmp, then insert 256 bits (composed of 4 packed 64-bit integers) from b into tmp at the location specified by imm8. Store tmp to dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_inserti64x4&expand=3188)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_inserti64x4(
    k: __mmask8,
    a: __m512i,
    b: __m256i,
    const IMM8: i32,
) -> __m512i;
```

## `insertf64x4`

```rust
/// Copy a to dst, then insert 256 bits (composed of 4 packed double-precision (64-bit) floating-point elements) from b into dst at the location specified by imm8.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_insertf64x4&expand=3167)
#[target_feature(enable = "avx512f")]
pub fn _mm512_insertf64x4(a: __m512d, b: __m256d, const IMM8: i32) -> __m512d;

/// Copy a to tmp, then insert 256 bits (composed of 4 packed double-precision (64-bit) floating-point elements) from b into tmp at the location specified by imm8. Store tmp to dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_insertf64x4&expand=3168)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_insertf64x4(
    src: __m512d,
    k: __mmask8,
    a: __m512d,
    b: __m256d,
    const IMM8: i32,
) -> __m512d;

/// Copy a to tmp, then insert 256 bits (composed of 4 packed double-precision (64-bit) floating-point elements) from b into tmp at the location specified by imm8. Store tmp to dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_insertf64x4&expand=3169)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_insertf64x4(
    k: __mmask8,
    a: __m512d,
    b: __m256d,
    const IMM8: i32,
) -> __m512d;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L26538).
