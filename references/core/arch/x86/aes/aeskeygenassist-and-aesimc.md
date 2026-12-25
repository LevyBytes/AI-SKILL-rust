# AES: preparing round keys with `_mm_aeskeygenassist_si128` and `_mm_aesimc_si128`

AES intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0.

## `aeskeygenassist_si128`

```rust
/// Assist in expanding the AES cipher key.
///
/// Assist in expanding the AES cipher key by computing steps towards
/// generating a round key for encryption cipher using data from `a` and an
/// 8-bit round constant `IMM8`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_aeskeygenassist_si128)
#[target_feature(enable = "aes")]
pub fn _mm_aeskeygenassist_si128(a: __m128i, const IMM8: i32) -> __m128i;
```

## `aesimc_si128`

```rust
/// Performs the `InvMixColumns` transformation on `a`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_aesimc_si128)
#[target_feature(enable = "aes")]
pub fn _mm_aesimc_si128(a: __m128i) -> __m128i;
```

Source: [`aes.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/aes.rs#L98).
