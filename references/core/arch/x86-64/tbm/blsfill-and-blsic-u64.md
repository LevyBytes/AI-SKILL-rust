# TBM: the lowest set bit with `_blsfill_u64` and `_blsic_u64`

TBM intrinsics, `std::arch::x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `blsfill_u64`

```rust
/// Sets all bits of `x` below the least significant one.
///
/// If there is no set bit in `x`, it sets all the bits.
#[target_feature(enable = "tbm")]
pub fn _blsfill_u64(x: u64) -> u64;
```

## `blsic_u64`

```rust
/// Clears least significant bit and sets all other bits.
///
/// If there is no set bit in `x`, it sets all the bits.
#[target_feature(enable = "tbm")]
pub fn _blsic_u64(x: u64) -> u64;
```

Source: [`tbm.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/tbm.rs#L107).
