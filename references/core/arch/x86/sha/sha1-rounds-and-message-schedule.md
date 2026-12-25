# SHA-1 with `_mm_sha1rnds4_epu32`, `_mm_sha1nexte_epu32`, `_mm_sha1msg1_epu32` and `_mm_sha1msg2_epu32`

SHA intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `sha1rnds4_epu32`

```rust
/// Performs four rounds of SHA1 operation using an initial SHA1 state (A,B,C,D)
/// from `a` and some pre-computed sum of the next 4 round message values
/// (unsigned 32-bit integers), and state variable E from `b`, and return the
/// updated SHA1 state (A,B,C,D). `FUNC` contains the logic functions and round
/// constants.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_sha1rnds4_epu32)
// Stable since 1.27.0
#[target_feature(enable = "sha")]
pub fn _mm_sha1rnds4_epu32(a: __m128i, b: __m128i, const FUNC: i32) -> __m128i;
```

## `sha1nexte_epu32`

```rust
/// Calculate SHA1 state variable E after four rounds of operation from the
/// current SHA1 state variable `a`, add that value to the scheduled values
/// (unsigned 32-bit integers) in `b`, and returns the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_sha1nexte_epu32)
// Stable since 1.27.0
#[target_feature(enable = "sha")]
pub fn _mm_sha1nexte_epu32(a: __m128i, b: __m128i) -> __m128i;
```

## `sha1msg1_epu32`

```rust
/// Performs an intermediate calculation for the next four SHA1 message values
/// (unsigned 32-bit integers) using previous message values from `a` and `b`,
/// and returning the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_sha1msg1_epu32)
// Stable since 1.27.0
#[target_feature(enable = "sha")]
pub fn _mm_sha1msg1_epu32(a: __m128i, b: __m128i) -> __m128i;
```

## `sha1msg2_epu32`

```rust
/// Performs the final calculation for the next four SHA1 message values
/// (unsigned 32-bit integers) using the intermediate result in `a` and the
/// previous message values in `b`, and returns the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_sha1msg2_epu32)
// Stable since 1.27.0
#[target_feature(enable = "sha")]
pub fn _mm_sha1msg2_epu32(a: __m128i, b: __m128i) -> __m128i;
```

Source: [`sha.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sha.rs#L95).
