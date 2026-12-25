# BMI1: counting trailing zeros with `_tzcnt_u64` and `_mm_tzcnt_64`

BMI intrinsics, `std::arch::x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `tzcnt_u64`

```rust
/// Counts the number of trailing least significant zero bits.
///
/// When the source operand is `0`, it returns its size in bits.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_tzcnt_u64)
#[target_feature(enable = "bmi1")]
pub fn _tzcnt_u64(x: u64) -> u64;
```

## `tzcnt_64`

```rust
/// Counts the number of trailing least significant zero bits.
///
/// When the source operand is `0`, it returns its size in bits.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_tzcnt_64)
#[target_feature(enable = "bmi1")]
pub fn _mm_tzcnt_64(x: u64) -> i64;
```

Source: [`bmi.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/bmi.rs#L107).
