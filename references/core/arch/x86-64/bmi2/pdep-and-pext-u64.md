# BMI2: scattering and gathering bits with `_pdep_u64` and `_pext_u64`

BMI2 intrinsics, `std::arch::x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `pdep_u64`

```rust
/// Scatter contiguous low order bits of `a` to the result at the positions
/// specified by the `mask`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_pdep_u64)
#[target_feature(enable = "bmi2")]
pub fn _pdep_u64(a: u64, mask: u64) -> u64;
```

## `pext_u64`

```rust
/// Gathers the bits of `x` specified by the `mask` into the contiguous low
/// order bit positions of the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_pext_u64)
#[target_feature(enable = "bmi2")]
pub fn _pext_u64(a: u64, mask: u64) -> u64;
```

Source: [`bmi2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/bmi2.rs#L55).
