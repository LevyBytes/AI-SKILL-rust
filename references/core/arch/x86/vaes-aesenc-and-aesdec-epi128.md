# VAES: AES rounds on 256-bit and 512-bit vectors with `_mm256_aesenc_epi128`, `_mm256_aesenclast_epi128`, `_mm256_aesdec_epi128`, `_mm256_aesdeclast_epi128` and the `_mm512_` forms

VAES intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0.

## `aesenc_epi128`

```rust
/// Performs one round of an AES encryption flow on each 128-bit word (state) in `a` using
/// the corresponding 128-bit word (key) in `round_key`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_aesenc_epi128)
#[target_feature(enable = "vaes")]
pub fn _mm256_aesenc_epi128(a: __m256i, round_key: __m256i) -> __m256i;

/// Performs one round of an AES encryption flow on each 128-bit word (state) in `a` using
/// the corresponding 128-bit word (key) in `round_key`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_aesenc_epi128)
#[target_feature(enable = "vaes,avx512f")]
pub fn _mm512_aesenc_epi128(a: __m512i, round_key: __m512i) -> __m512i;
```

## `aesenclast_epi128`

```rust
/// Performs the last round of an AES encryption flow on each 128-bit word (state) in `a` using
/// the corresponding 128-bit word (key) in `round_key`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_aesenclast_epi128)
#[target_feature(enable = "vaes")]
pub fn _mm256_aesenclast_epi128(a: __m256i, round_key: __m256i) -> __m256i;

/// Performs the last round of an AES encryption flow on each 128-bit word (state) in `a` using
/// the corresponding 128-bit word (key) in `round_key`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_aesenclast_epi128)
#[target_feature(enable = "vaes,avx512f")]
pub fn _mm512_aesenclast_epi128(a: __m512i, round_key: __m512i) -> __m512i;
```

## `aesdec_epi128`

```rust
/// Performs one round of an AES decryption flow on each 128-bit word (state) in `a` using
/// the corresponding 128-bit word (key) in `round_key`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_aesdec_epi128)
#[target_feature(enable = "vaes")]
pub fn _mm256_aesdec_epi128(a: __m256i, round_key: __m256i) -> __m256i;

/// Performs one round of an AES decryption flow on each 128-bit word (state) in `a` using
/// the corresponding 128-bit word (key) in `round_key`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_aesdec_epi128)
#[target_feature(enable = "vaes,avx512f")]
pub fn _mm512_aesdec_epi128(a: __m512i, round_key: __m512i) -> __m512i;
```

## `aesdeclast_epi128`

```rust
/// Performs the last round of an AES decryption flow on each 128-bit word (state) in `a` using
/// the corresponding 128-bit word (key) in `round_key`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm256_aesdeclast_epi128)
#[target_feature(enable = "vaes")]
pub fn _mm256_aesdeclast_epi128(a: __m256i, round_key: __m256i) -> __m256i;

/// Performs the last round of an AES decryption flow on each 128-bit word (state) in `a` using
/// the corresponding 128-bit word (key) in `round_key`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_aesdeclast_epi128)
#[target_feature(enable = "vaes,avx512f")]
pub fn _mm512_aesdeclast_epi128(a: __m512i, round_key: __m512i) -> __m512i;
```

Source: [`vaes.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/vaes.rs#L44).
