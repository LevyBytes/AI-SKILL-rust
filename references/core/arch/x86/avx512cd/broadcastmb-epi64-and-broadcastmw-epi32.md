# AVX-512CD: `broadcastmb_epi64` and `broadcastmw_epi32`, a mask as an integer in every element

AVX-512CD intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `broadcastmb_epi64`

```rust
/// Broadcast the low 8-bits from input mask k to all 64-bit elements of dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_broadcastmb_epi64&expand=550)
#[target_feature(enable = "avx512cd")]
pub fn _mm512_broadcastmb_epi64(k: __mmask8) -> __m512i;

/// Broadcast the low 8-bits from input mask k to all 64-bit elements of dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_broadcastmb_epi64&expand=549)
#[target_feature(enable = "avx512cd,avx512vl")]
pub fn _mm256_broadcastmb_epi64(k: __mmask8) -> __m256i;

/// Broadcast the low 8-bits from input mask k to all 64-bit elements of dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_broadcastmb_epi64&expand=548)
#[target_feature(enable = "avx512cd,avx512vl")]
pub fn _mm_broadcastmb_epi64(k: __mmask8) -> __m128i;
```

## `broadcastmw_epi32`

```rust
/// Broadcast the low 16-bits from input mask k to all 32-bit elements of dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_broadcastmw_epi32&expand=553)
#[target_feature(enable = "avx512cd")]
pub fn _mm512_broadcastmw_epi32(k: __mmask16) -> __m512i;

/// Broadcast the low 16-bits from input mask k to all 32-bit elements of dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_broadcastmw_epi32&expand=552)
#[target_feature(enable = "avx512cd,avx512vl")]
pub fn _mm256_broadcastmw_epi32(k: __mmask16) -> __m256i;

/// Broadcast the low 16-bits from input mask k to all 32-bit elements of dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_broadcastmw_epi32&expand=551)
#[target_feature(enable = "avx512cd,avx512vl")]
pub fn _mm_broadcastmw_epi32(k: __mmask16) -> __m128i;
```

Source: [`avx512cd.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512cd.rs#L51).
