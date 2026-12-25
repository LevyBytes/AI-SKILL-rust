# TBM: masks from trailing ones and zeros with `_t1mskc_u64` and `_tzmsk_u64`

TBM intrinsics, `std::arch::x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `t1mskc_u64`

```rust
/// Clears all bits below the least significant zero of `x` and sets all other
/// bits.
///
/// If the least significant bit of `x` is `0`, it sets all bits.
#[target_feature(enable = "tbm")]
pub fn _t1mskc_u64(x: u64) -> u64;
```

## `tzmsk_u64`

```rust
/// Sets all bits below the least significant one of `x` and clears all other
/// bits.
///
/// If the least significant bit of `x` is 1, it returns zero.
#[target_feature(enable = "tbm")]
pub fn _tzmsk_u64(x: u64) -> u64;
```

Source: [`tbm.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/tbm.rs#L132).
