# SHA-256 with `_mm_sha256rnds2_epu32`, `_mm_sha256msg1_epu32` and `_mm_sha256msg2_epu32`

SHA intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `sha256rnds2_epu32`

```rust
/// Performs 2 rounds of SHA256 operation using an initial SHA256 state
/// (C,D,G,H) from `a`, an initial SHA256 state (A,B,E,F) from `b`, and a
/// pre-computed sum of the next 2 round message values (unsigned 32-bit
/// integers) and the corresponding round constants from `k`, and store the
/// updated SHA256 state (A,B,E,F) in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_sha256rnds2_epu32)
// Stable since 1.27.0
#[target_feature(enable = "sha")]
pub fn _mm_sha256rnds2_epu32(a: __m128i, b: __m128i, k: __m128i) -> __m128i;
```

## `sha256msg1_epu32`

```rust
/// Performs an intermediate calculation for the next four SHA256 message values
/// (unsigned 32-bit integers) using previous message values from `a` and `b`,
/// and return the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_sha256msg1_epu32)
// Stable since 1.27.0
#[target_feature(enable = "sha")]
pub fn _mm_sha256msg1_epu32(a: __m128i, b: __m128i) -> __m128i;
```

## `sha256msg2_epu32`

```rust
/// Performs the final calculation for the next four SHA256 message values
/// (unsigned 32-bit integers) using previous message values from `a` and `b`,
/// and return the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_sha256msg2_epu32)
// Stable since 1.27.0
#[target_feature(enable = "sha")]
pub fn _mm_sha256msg2_epu32(a: __m128i, b: __m128i) -> __m128i;
```

Source: [`sha.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sha.rs#L137).
