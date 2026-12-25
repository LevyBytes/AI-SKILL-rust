# BMI2: zeroing high bits with `_bzhi_u32`

BMI2 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `bzhi_u32`

```rust
/// Zeroes higher bits of `a` >= `index`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_bzhi_u32)
#[target_feature(enable = "bmi2")]
pub fn _bzhi_u32(a: u32, index: u32) -> u32;
```

Source: [`bmi2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/bmi2.rs#L42).
