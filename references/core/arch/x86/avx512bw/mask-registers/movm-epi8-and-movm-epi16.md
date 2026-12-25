# AVX-512BW: `movm_epi8` and `movm_epi16`, a mask to a vector

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `movm_epi8`

```rust
/// Set each packed 8-bit integer in dst to all ones or all zeros based on the value of the corresponding bit in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_movm_epi8&expand=3895)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_movm_epi8(k: __mmask64) -> __m512i;

/// Set each packed 8-bit integer in dst to all ones or all zeros based on the value of the corresponding bit in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_movm_epi8&expand=3894)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_movm_epi8(k: __mmask32) -> __m256i;

/// Set each packed 8-bit integer in dst to all ones or all zeros based on the value of the corresponding bit in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_movm_epi8&expand=3893)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_movm_epi8(k: __mmask16) -> __m128i;
```

## `movm_epi16`

```rust
/// Set each packed 16-bit integer in dst to all ones or all zeros based on the value of the corresponding bit in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_movm_epi16&expand=3886)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_movm_epi16(k: __mmask32) -> __m512i;

/// Set each packed 16-bit integer in dst to all ones or all zeros based on the value of the corresponding bit in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_movm_epi16&expand=3885)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm256_movm_epi16(k: __mmask16) -> __m256i;

/// Set each packed 16-bit integer in dst to all ones or all zeros based on the value of the corresponding bit in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_movm_epi16&expand=3884)
#[target_feature(enable = "avx512bw,avx512vl")]
pub fn _mm_movm_epi16(k: __mmask8) -> __m128i;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L10895).
