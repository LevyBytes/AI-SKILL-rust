# BMI1: AND with an inverted operand, `_andn_u32`

BMI1 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `andn_u32`

```rust
/// Bitwise logical `AND` of inverted `a` with `b`.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_andn_u32)
#[target_feature(enable = "bmi1")]
pub fn _andn_u32(a: u32, b: u32) -> u32;
```

Source: [`bmi1.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/bmi1.rs#L50).
