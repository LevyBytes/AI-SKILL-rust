# BMI1: extracting a bit field with `_bextr_u32` and `_bextr2_u32`

BMI1 intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `bextr_u32`

```rust
/// Extracts bits in range [`start`, `start` + `length`) from `a` into
/// the least significant bits of the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_bextr_u32)
// Stable since 1.27.0
#[target_feature(enable = "bmi1")]
pub fn _bextr_u32(a: u32, start: u32, len: u32) -> u32;
```

## `bextr2_u32`

```rust
/// Extracts bits of `a` specified by `control` into
/// the least significant bits of the result.
///
/// Bits `[7,0]` of `control` specify the index to the first bit in the range
/// to be extracted, and bits `[15,8]` specify the length of the range.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_bextr2_u32)
// Stable since 1.27.0
#[target_feature(enable = "bmi1")]
pub fn _bextr2_u32(a: u32, control: u32) -> u32;
```

Source: [`bmi1.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/bmi1.rs#L23).
