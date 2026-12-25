# BMI2: full-width multiplication with `_mulx_u64`

BMI2 intrinsics, `std::arch::x86_64`. Stable since 1.27.0 unless an entry says otherwise.

## `mulx_u64`

```rust
/// Unsigned multiply without affecting flags.
///
/// Unsigned multiplication of `a` with `b` returning a pair `(lo, hi)` with
/// the low half and the high half of the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mulx_u64)
// Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "bmi2")]
pub fn _mulx_u64(a: u64, b: u64, hi: &mut u64) -> u64;
```

Source: [`bmi2.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/bmi2.rs#L28).
