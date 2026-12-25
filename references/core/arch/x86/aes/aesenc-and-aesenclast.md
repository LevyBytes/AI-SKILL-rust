# AES: encryption rounds `_mm_aesenc_si128` and `_mm_aesenclast_si128`

AES intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0.

## `aesenc_si128`

```rust
/// Performs one round of an AES encryption flow on data (state) in `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_aesenc_si128)
#[target_feature(enable = "aes")]
pub fn _mm_aesenc_si128(a: __m128i, round_key: __m128i) -> __m128i;
```

## `aesenclast_si128`

```rust
/// Performs the last round of an AES encryption flow on data (state) in `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_aesenclast_si128)
#[target_feature(enable = "aes")]
pub fn _mm_aesenclast_si128(a: __m128i, round_key: __m128i) -> __m128i;
```

Source: [`aes.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/aes.rs#L60).
