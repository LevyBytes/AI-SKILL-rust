# BMI1: extracting a bit field with `_bextr_u64` and `_bextr2_u64`

BMI intrinsics, `std::arch::x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `bextr_u64`

```rust
/// Extracts bits in range [`start`, `start` + `length`) from `a` into
/// the least significant bits of the result.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_bextr_u64)
// Stable since 1.27.0
#[target_feature(enable = "bmi1")]
pub fn _bextr_u64(a: u64, start: u32, len: u32) -> u64;
```

## `bextr2_u64`

```rust
/// Extracts bits of `a` specified by `control` into
/// the least significant bits of the result.
///
/// Bits `[7,0]` of `control` specify the index to the first bit in the range
/// to be extracted, and bits `[15,8]` specify the length of the range.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_bextr2_u64)
// Stable since 1.27.0
#[target_feature(enable = "bmi1")]
pub fn _bextr2_u64(a: u64, control: u64) -> u64;
```

Source: [`bmi.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/bmi.rs#L24).
