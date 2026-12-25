# Hexagon scalar: unsigned ordering of one byte or halfword with `cmpb_gtu` and `cmph_gtu`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `cmpb_gtu`

```rust
/// `Pd4=cmpb.gtu(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_cmpb_gtu_RR(rs: i32, rt: i32) -> i32;

/// `Pd4=cmpb.gtu(Rs32,#u7)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_cmpb_gtu_RI(rs: i32, const IU7: u32) -> i32;
```

## `cmph_gtu`

```rust
/// `Pd4=cmph.gtu(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_cmph_gtu_RR(rs: i32, rt: i32) -> i32;

/// `Pd4=cmph.gtu(Rs32,#u7)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_cmph_gtu_RI(rs: i32, const IU7: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3684).
