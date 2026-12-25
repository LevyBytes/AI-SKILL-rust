# AVX-512F: testing masks for all zeros or all ones with `_kortest_mask16_u8`, `_kortestz_mask16_u8` and `_kortestc_mask16_u8`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `kortest_mask16_u8`

```rust
/// Compute the bitwise OR of 16-bit masks a and b. If the result is all zeros, store 1 in dst, otherwise
/// store 0 in dst. If the result is all ones, store 1 in all_ones, otherwise store 0 in all_ones.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kortest_mask16_u8)
#[target_feature(enable = "avx512f")]
pub unsafe fn _kortest_mask16_u8(a: __mmask16, b: __mmask16, all_ones: *mut u8) -> u8;
```

## `kortestc_mask16_u8`

```rust
/// Compute the bitwise OR of 16-bit masks a and b. If the result is all ones, store 1 in dst, otherwise
/// store 0 in dst.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kortestc_mask16_u8)
#[target_feature(enable = "avx512f")]
pub fn _kortestc_mask16_u8(a: __mmask16, b: __mmask16) -> u8;
```

## `kortestz_mask16_u8`

```rust
/// Compute the bitwise OR of 16-bit masks a and b. If the result is all zeros, store 1 in dst, otherwise
/// store 0 in dst.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kortestz_mask16_u8)
#[target_feature(enable = "avx512f")]
pub fn _kortestz_mask16_u8(a: __mmask16, b: __mmask16) -> u8;
```

## `kortestc`

```rust
/// Performs bitwise OR between k1 and k2, storing the result in dst. CF flag is set if dst consists of all 1's.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_kortestc&expand=3247)
#[target_feature(enable = "avx512f")]
pub fn _mm512_kortestc(a: __mmask16, b: __mmask16) -> i32;
```

## `kortestz`

```rust
/// Performs bitwise OR between k1 and k2, storing the result in dst. ZF flag is set if dst is 0.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_kortestz)
#[target_feature(enable = "avx512f")]
pub fn _mm512_kortestz(a: __mmask16, b: __mmask16) -> i32;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L30471).
