# AVX-512F: rearranging 64-bit integers within 256-bit lanes with `permutex_epi64`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `permutex_epi64`

```rust
/// Shuffle 64-bit integers in a within 256-bit lanes using the control in imm8, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_permutex_epi64&expand=4208)
#[target_feature(enable = "avx512f")]
pub fn _mm512_permutex_epi64(a: __m512i, const MASK: i32) -> __m512i;

/// Shuffle 64-bit integers in a within 256-bit lanes using the control in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask_permutex_epi64&expand=4206)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask_permutex_epi64(
    src: __m512i,
    k: __mmask8,
    a: __m512i,
    const MASK: i32,
) -> __m512i;

/// Shuffle 64-bit integers in a within 256-bit lanes using the control in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_maskz_permutex_epi64&expand=4207)
#[target_feature(enable = "avx512f")]
pub fn _mm512_maskz_permutex_epi64(k: __mmask8, a: __m512i, const MASK: i32) -> __m512i;

/// Shuffle 64-bit integers in a within 256-bit lanes using the control in imm8, and store the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_permutex_epi64&expand=4205)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_permutex_epi64(a: __m256i, const MASK: i32) -> __m256i;

/// Shuffle 64-bit integers in a within 256-bit lanes using the control in imm8, and store the results in dst using writemask k (elements are copied from src when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_mask_permutex_epi64&expand=4203)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_mask_permutex_epi64(
    src: __m256i,
    k: __mmask8,
    a: __m256i,
    const MASK: i32,
) -> __m256i;
```

```rust
/// Shuffle 64-bit integers in a within 256-bit lanes using the control in imm8, and store the results in dst using zeromask k (elements are zeroed out when the corresponding mask bit is not set).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_maskz_permutex_epi64&expand=4204)
#[target_feature(enable = "avx512f,avx512vl")]
pub fn _mm256_maskz_permutex_epi64(k: __mmask8, a: __m256i, const MASK: i32) -> __m256i;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L23107).
