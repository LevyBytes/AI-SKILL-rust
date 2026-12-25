# BMI1: AND with an inverted operand, `_andn_u64`

BMI intrinsics, `std::arch::x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `andn_u64`

```rust
/// Bitwise logical `AND` of inverted `a` with `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_andn_u64)
#[target_feature(enable = "bmi1")]
pub fn _andn_u64(a: u64, b: u64) -> u64;
```

Source: [`bmi.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/bmi.rs#L52).
