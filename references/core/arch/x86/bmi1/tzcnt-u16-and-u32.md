# BMI1: counting trailing zeros with `_tzcnt_u16`, `_tzcnt_u32` and `_mm_tzcnt_32`

BMI1 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `tzcnt_u16`

```rust
/// Counts the number of trailing least significant zero bits.
///
/// When the source operand is `0`, it returns its size in bits.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_tzcnt_u16)
// Stable since 1.82.0; const is nightly-only: `stdarch_const_x86`
#[target_feature(enable = "bmi1")]
pub fn _tzcnt_u16(x: u16) -> u16;
```

## `tzcnt_u32`

```rust
/// Counts the number of trailing least significant zero bits.
///
/// When the source operand is `0`, it returns its size in bits.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_tzcnt_u32)
#[target_feature(enable = "bmi1")]
pub fn _tzcnt_u32(x: u32) -> u32;
```

## `tzcnt_32`

```rust
/// Counts the number of trailing least significant zero bits.
///
/// When the source operand is `0`, it returns its size in bits.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_mm_tzcnt_32)
#[target_feature(enable = "bmi1")]
pub fn _mm_tzcnt_32(x: u32) -> i32;
```

Source: [`bmi1.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/bmi1.rs#L102).
