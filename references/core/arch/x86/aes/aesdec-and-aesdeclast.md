# AES: decryption rounds `_mm_aesdec_si128` and `_mm_aesdeclast_si128`

AES intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0.

## `aesdec_si128`

```rust
/// Performs one round of an AES decryption flow on data (state) in `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_aesdec_si128)
#[target_feature(enable = "aes")]
pub fn _mm_aesdec_si128(a: __m128i, round_key: __m128i) -> __m128i;
```

## `aesdeclast_si128`

```rust
/// Performs the last round of an AES decryption flow on data (state) in `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_aesdeclast_si128)
#[target_feature(enable = "aes")]
pub fn _mm_aesdeclast_si128(a: __m128i, round_key: __m128i) -> __m128i;
```

Source: [`aes.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/aes.rs#L38).
