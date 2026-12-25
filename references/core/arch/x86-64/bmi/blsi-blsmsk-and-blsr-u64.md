# BMI1: the lowest set bit with `_blsi_u64`, `_blsmsk_u64` and `_blsr_u64`

BMI intrinsics, `std::arch::x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `blsi_u64`

```rust
/// Extracts lowest set isolated bit.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_blsi_u64)
#[target_feature(enable = "bmi1")]
pub fn _blsi_u64(x: u64) -> u64;
```

## `blsmsk_u64`

```rust
/// Gets mask up to lowest set bit.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_blsmsk_u64)
#[target_feature(enable = "bmi1")]
pub fn _blsmsk_u64(x: u64) -> u64;
```

## `blsr_u64`

```rust
/// Resets the lowest set bit of `x`.
///
/// If `x` is sets CF.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_blsr_u64)
#[target_feature(enable = "bmi1")]
pub fn _blsr_u64(x: u64) -> u64;
```

Source: [`bmi.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/bmi.rs#L65).
