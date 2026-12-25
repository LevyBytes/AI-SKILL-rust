# SM4 cipher with `_mm_sm4rnds4_epi32`, `_mm256_sm4rnds4_epi32`, `_mm_sm4key4_epi32` and `_mm256_sm4key4_epi32`

SHA intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `sm4rnds4_epi32`

```rust
/// This intrinsic performs four rounds of SM4 encryption. The intrinsic operates on independent
/// 128-bit lanes. The calculated results are stored in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_sm4rnds4_epi32)
#[target_feature(enable = "sm4,avx")]
pub fn _mm_sm4rnds4_epi32(a: __m128i, b: __m128i) -> __m128i;

/// This intrinsic performs four rounds of SM4 encryption. The intrinsic operates on independent
/// 128-bit lanes. The calculated results are stored in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_sm4rnds4_epi32)
#[target_feature(enable = "sm4,avx")]
pub fn _mm256_sm4rnds4_epi32(a: __m256i, b: __m256i) -> __m256i;
```

## `sm4key4_epi32`

```rust
/// This intrinsic performs four rounds of SM4 key expansion. The intrinsic operates on independent
/// 128-bit lanes. The calculated results are stored in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_sm4key4_epi32)
#[target_feature(enable = "sm4,avx")]
pub fn _mm_sm4key4_epi32(a: __m128i, b: __m128i) -> __m128i;

/// This intrinsic performs four rounds of SM4 key expansion. The intrinsic operates on independent
/// 128-bit lanes. The calculated results are stored in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_sm4key4_epi32)
#[target_feature(enable = "sm4,avx")]
pub fn _mm256_sm4key4_epi32(a: __m256i, b: __m256i) -> __m256i;
```

Source: [`sha.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sha.rs#L263).
