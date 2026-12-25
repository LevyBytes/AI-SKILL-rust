# TBM: masks from trailing ones and zeros with `_t1mskc_u32` and `_tzmsk_u32`

TBM intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `t1mskc_u32`

```rust
/// Clears all bits below the least significant zero of `x` and sets all other
/// bits.
///
/// If the least significant bit of `x` is `0`, it sets all bits.
#[target_feature(enable = "tbm")]
pub fn _t1mskc_u32(x: u32) -> u32;
```

## `tzmsk_u32`

```rust
/// Sets all bits below the least significant one of `x` and clears all other
/// bits.
///
/// If the least significant bit of `x` is 1, it returns zero.
#[target_feature(enable = "tbm")]
pub fn _tzmsk_u32(x: u32) -> u32;
```

Source: [`tbm.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/tbm.rs#L132).
