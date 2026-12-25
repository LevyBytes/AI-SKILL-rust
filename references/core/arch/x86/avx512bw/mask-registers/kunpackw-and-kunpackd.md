# AVX-512BW: `_mm512_kunpackw` and `_mm512_kunpackd`, one mask from two halves

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `kunpackw`

```rust
/// Unpack and interleave 16 bits from masks a and b, and store the 32-bit result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_kunpackw)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_kunpackw(a: __mmask32, b: __mmask32) -> __mmask32;
```

## `kunpackd`

```rust
/// Unpack and interleave 32 bits from masks a and b, and store the 64-bit result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm512_kunpackd)
#[target_feature(enable = "avx512bw")]
pub fn _mm512_kunpackd(a: __mmask64, b: __mmask64) -> __mmask64;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L11322).
