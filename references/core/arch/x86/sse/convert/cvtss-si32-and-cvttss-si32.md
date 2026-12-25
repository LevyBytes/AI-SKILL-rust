# SSE: lowest float to `i32`, rounding with `_mm_cvtss_si32` and `_mm_cvt_ss2si`, truncating with `_mm_cvttss_si32` and `_mm_cvtt_ss2si`

SSE intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `cvtss_si32`

```rust
/// Converts the lowest 32 bit float in the input vector to a 32 bit integer.
///
/// The result is rounded according to the current rounding mode. If the result
/// cannot be represented as a 32 bit integer the result will be `0x8000_0000`
/// (`i32::MIN`).
///
/// This corresponds to the `CVTSS2SI` instruction (with 32 bit output).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtss_si32)
#[target_feature(enable = "sse")]
pub fn _mm_cvtss_si32(a: __m128) -> i32;
```

## `cvt_ss2si`

```rust
/// Alias for [`_mm_cvtss_si32`](fn._mm_cvtss_si32.html).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvt_ss2si)
#[target_feature(enable = "sse")]
pub fn _mm_cvt_ss2si(a: __m128) -> i32;
```

## `cvttss_si32`

```rust
/// Converts the lowest 32 bit float in the input vector to a 32 bit integer
/// with
/// truncation.
///
/// The result is rounded always using truncation (round towards zero). If the
/// result cannot be represented as a 32 bit integer the result will be
/// `0x8000_0000` (`i32::MIN`).
///
/// This corresponds to the `CVTTSS2SI` instruction (with 32 bit output).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvttss_si32)
#[target_feature(enable = "sse")]
pub fn _mm_cvttss_si32(a: __m128) -> i32;
```

## `cvtt_ss2si`

```rust
/// Alias for [`_mm_cvttss_si32`](fn._mm_cvttss_si32.html).
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_cvtt_ss2si)
#[target_feature(enable = "sse")]
pub fn _mm_cvtt_ss2si(a: __m128) -> i32;
```

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L828).
