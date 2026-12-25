# TBM: the lowest zero bit with `_blcfill_u32`, `_blci_u32`, `_blcic_u32`, `_blcmsk_u32` and `_blcs_u32`

TBM intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `blcfill_u32`

```rust
/// Clears all bits below the least significant zero bit of `x`.
///
/// If there is no zero bit in `x`, it returns zero.
#[target_feature(enable = "tbm")]
pub fn _blcfill_u32(x: u32) -> u32;
```

## `blci_u32`

```rust
/// Sets all bits of `x` to 1 except for the least significant zero bit.
///
/// If there is no zero bit in `x`, it sets all bits.
#[target_feature(enable = "tbm")]
pub fn _blci_u32(x: u32) -> u32;
```

## `blcic_u32`

```rust
/// Sets the least significant zero bit of `x` and clears all other bits.
///
/// If there is no zero bit in `x`, it returns zero.
#[target_feature(enable = "tbm")]
pub fn _blcic_u32(x: u32) -> u32;
```

## `blcmsk_u32`

```rust
/// Sets the least significant zero bit of `x` and clears all bits above
/// that bit.
///
/// If there is no zero bit in `x`, it sets all the bits.
#[target_feature(enable = "tbm")]
pub fn _blcmsk_u32(x: u32) -> u32;
```

## `blcs_u32`

```rust
/// Sets the least significant zero bit of `x`.
///
/// If there is no zero bit in `x`, it returns `x`.
#[target_feature(enable = "tbm")]
pub fn _blcs_u32(x: u32) -> u32;
```

Source: [`tbm.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/tbm.rs#L46).
