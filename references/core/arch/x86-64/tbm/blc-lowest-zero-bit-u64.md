# TBM: the lowest zero bit with `_blcfill_u64`, `_blci_u64`, `_blcic_u64`, `_blcmsk_u64` and `_blcs_u64`

TBM intrinsics, `std::arch::x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86` unless an entry says otherwise.

## `blcfill_u64`

```rust
/// Clears all bits below the least significant zero bit of `x`.
///
/// If there is no zero bit in `x`, it returns zero.
#[target_feature(enable = "tbm")]
pub fn _blcfill_u64(x: u64) -> u64;
```

## `blci_u64`

```rust
/// Sets all bits of `x` to 1 except for the least significant zero bit.
///
/// If there is no zero bit in `x`, it sets all bits.
#[target_feature(enable = "tbm")]
pub fn _blci_u64(x: u64) -> u64;
```

## `blcic_u64`

```rust
/// Sets the least significant zero bit of `x` and clears all other bits.
///
/// If there is no zero bit in `x`, it returns zero.
#[target_feature(enable = "tbm")]
pub fn _blcic_u64(x: u64) -> u64;
```

## `blcmsk_u64`

```rust
/// Sets the least significant zero bit of `x` and clears all bits above
/// that bit.
///
/// If there is no zero bit in `x`, it sets all the bits.
#[target_feature(enable = "tbm")]
pub fn _blcmsk_u64(x: u64) -> u64;
```

## `blcs_u64`

```rust
/// Sets the least significant zero bit of `x`.
///
/// If there is no zero bit in `x`, it returns `x`.
#[target_feature(enable = "tbm")]
pub fn _blcs_u64(x: u64) -> u64;
```

Source: [`tbm.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86_64/tbm.rs#L46).
