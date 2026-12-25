# BMI2: scattering and gathering bits with `_pdep_u32` and `_pext_u32`

BMI2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `pdep_u32`

```rust
/// Scatter contiguous low order bits of `a` to the result at the positions
/// specified by the `mask`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_pdep_u32)
#[target_feature(enable = "bmi2")]
pub fn _pdep_u32(a: u32, mask: u32) -> u32;
```

## `pext_u32`

```rust
/// Gathers the bits of `x` specified by the `mask` into the contiguous low
/// order bit positions of the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_pext_u32)
#[target_feature(enable = "bmi2")]
pub fn _pext_u32(a: u32, mask: u32) -> u32;
```

Source: [`bmi2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/bmi2.rs#L54).
