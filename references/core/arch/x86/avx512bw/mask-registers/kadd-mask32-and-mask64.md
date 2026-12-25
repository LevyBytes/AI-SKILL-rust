# AVX-512BW: `_kadd_mask32` and `_kadd_mask64`, addition of masks

AVX-512BW intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `kadd_mask32`

```rust
/// Add 32-bit masks in a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kadd_mask32&expand=3207)
#[target_feature(enable = "avx512bw")]
pub fn _kadd_mask32(a: __mmask32, b: __mmask32) -> __mmask32;
```

## `kadd_mask64`

```rust
/// Add 64-bit masks in a and b, and store the result in k.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_kadd_mask64&expand=3208)
#[target_feature(enable = "avx512bw")]
pub fn _kadd_mask64(a: __mmask64, b: __mmask64) -> __mmask64;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512bw.rs#L10967).
