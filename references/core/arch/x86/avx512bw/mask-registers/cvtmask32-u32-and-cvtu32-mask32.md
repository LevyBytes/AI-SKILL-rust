# AVX-512BW: `_cvtmask32_u32` and `_cvtu32_mask32`

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `cvtmask32_u32`

```rust
/// Convert 32-bit mask a into an integer value, and store the result in dst.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#_cvtmask32_u32)
#[target_feature(enable = "avx512bw")]
pub fn _cvtmask32_u32(a: __mmask32) -> u32;
```

## `cvtu32_mask32`

```rust
/// Convert integer value a into an 32-bit mask, and store the result in k.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_cvtu32_mask32)
#[target_feature(enable = "avx512bw")]
pub fn _cvtu32_mask32(a: u32) -> __mmask32;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L10945).
