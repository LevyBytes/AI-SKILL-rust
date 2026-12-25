# AVX-512F: converting masks to and from integers with `_mm512_int2mask`, `_mm512_mask2int`, `_cvtmask16_u32`, `_cvtu32_mask16` and `_mm512_kmov`

AVX-512F intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `int2mask`

```rust
/// Converts integer mask into bitmask, storing the result in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_int2mask&expand=3189)
#[target_feature(enable = "avx512f")]
pub fn _mm512_int2mask(mask: i32) -> __mmask16;
```

## `mask2int`

```rust
/// Converts bit mask k1 into an integer value, storing the results in dst.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_mask2int&expand=3544)
#[target_feature(enable = "avx512f")]
pub fn _mm512_mask2int(k1: __mmask16) -> i32;
```

## `cvtmask16_u32`

```rust
/// Convert 16-bit mask a into an integer value, and store the result in dst.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_cvtmask16_u32)
#[target_feature(enable = "avx512f")]
pub fn _cvtmask16_u32(a: __mmask16) -> u32;
```

## `cvtu32_mask16`

```rust
/// Convert 32-bit integer value a to an 16-bit mask and store the result in dst.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_cvtu32_mask16)
#[target_feature(enable = "avx512f")]
pub fn _cvtu32_mask16(a: u32) -> __mmask16;
```

## `kmov`

```rust
/// Copy 16-bit mask a to k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=mm512_kmov&expand=3228)
#[target_feature(enable = "avx512f")]
pub fn _mm512_kmov(a: __mmask16) -> __mmask16;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L30566).
