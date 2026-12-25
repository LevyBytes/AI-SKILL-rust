# BMI1: the lowest set bit with `_blsi_u32`, `_blsmsk_u32` and `_blsr_u32`

BMI1 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `blsi_u32`

```rust
/// Extracts lowest set isolated bit.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_blsi_u32)
#[target_feature(enable = "bmi1")]
pub fn _blsi_u32(x: u32) -> u32;
```

## `blsmsk_u32`

```rust
/// Gets mask up to lowest set bit.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_blsmsk_u32)
#[target_feature(enable = "bmi1")]
pub fn _blsmsk_u32(x: u32) -> u32;
```

## `blsr_u32`

```rust
/// Resets the lowest set bit of `x`.
///
/// If `x` is sets CF.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_blsr_u32)
#[target_feature(enable = "bmi1")]
pub fn _blsr_u32(x: u32) -> u32;
```

Source: [`bmi1.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/bmi1.rs#L62).
