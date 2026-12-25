# TBM: extracting a bit field with `_bextri_u32`

TBM intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `bextri_u32`

```rust
/// Extracts bits of `a` specified by `control` into
/// the least significant bits of the result.
///
/// Bits `[7,0]` of `control` specify the index to the first bit in the range to
/// be extracted, and bits `[15,8]` specify the length of the range. For any bit
/// position in the specified range that lie beyond the MSB of the source operand,
/// zeroes will be written. If the range is empty, the result is zero.
// Stable since 1.82.0
#[target_feature(enable = "tbm")]
pub fn _bextri_u32(a: u32, const CONTROL: u32) -> u32;
```

Source: [`tbm.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/tbm.rs#L33).
