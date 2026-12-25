# Hexagon scalar: testing several bits with `bitsset`, `bitsclr`, `not_bitsset` and `not_bitsclr`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `bitsset`

```rust
/// `Pd4=bitsset(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_bitsset_RR(rs: i32, rt: i32) -> i32;
```

## `bitsclr`

```rust
/// `Pd4=bitsclr(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_bitsclr_RR(rs: i32, rt: i32) -> i32;

/// `Pd4=bitsclr(Rs32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_bitsclr_RI(rs: i32, const IU6: u32) -> i32;
```

## `not_bitsset`

```rust
/// `Pd4=!bitsset(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_not_bitsset_RR(rs: i32, rt: i32) -> i32;
```

## `not_bitsclr`

```rust
/// `Pd4=!bitsclr(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_not_bitsclr_RR(rs: i32, rt: i32) -> i32;

/// `Pd4=!bitsclr(Rs32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_not_bitsclr_RI(rs: i32, const IU6: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4274).
