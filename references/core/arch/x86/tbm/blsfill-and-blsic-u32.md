# TBM: the lowest set bit with `_blsfill_u32` and `_blsic_u32`

TBM intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `blsfill_u32`

```rust
/// Sets all bits of `x` below the least significant one.
///
/// If there is no set bit in `x`, it sets all the bits.
#[target_feature(enable = "tbm")]
pub fn _blsfill_u32(x: u32) -> u32;
```

## `blsic_u32`

```rust
/// Clears least significant bit and sets all other bits.
///
/// If there is no set bit in `x`, it sets all the bits.
#[target_feature(enable = "tbm")]
pub fn _blsic_u32(x: u32) -> u32;
```

Source: [`tbm.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/tbm.rs#L107).
