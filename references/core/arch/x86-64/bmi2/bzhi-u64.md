# BMI2: zeroing high bits with `_bzhi_u64`

BMI2 intrinsics, `std::arch::x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `bzhi_u64`

```rust
/// Zeroes higher bits of `a` >= `index`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_bzhi_u64)
#[target_feature(enable = "bmi2")]
pub fn _bzhi_u64(a: u64, index: u32) -> u64;
```

Source: [`bmi2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/bmi2.rs#L42).
