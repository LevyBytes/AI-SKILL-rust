# AVX-512BW: between `__mmask64` and `u64` with `_cvtmask64_u64` and `_cvtu64_mask64`

AVX-512BW intrinsics, `std::arch::x86_64`. Stable since 1.89.0; const is nightly-only: `stdarch_const_x86`.

## `cvtmask64_u64`

```rust
/// Convert 64-bit mask a into an integer value, and store the result in dst.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_cvtmask64_u64)
#[target_feature(enable = "avx512bw")]
pub fn _cvtmask64_u64(a: __mmask64) -> u64;
```

## `cvtu64_mask64`

```rust
/// Convert integer value a into an 64-bit mask, and store the result in k.
///
/// [Intel's Documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_cvtu64_mask64)
#[target_feature(enable = "avx512bw")]
pub fn _cvtu64_mask64(a: u64) -> __mmask64;
```

Source: [`avx512bw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/avx512bw.rs#L10).
