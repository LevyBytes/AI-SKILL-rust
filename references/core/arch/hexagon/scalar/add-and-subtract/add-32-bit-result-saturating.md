# Hexagon scalar: `add` with a 32-bit result, saturating (`Q6_R_add_RR_sat`, `Q6_R_add_RhRl_sat_s16`)

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `add`

```rust
/// `Rd32=add(Rt32.h,Rs32.h):sat:<<16`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_RhRh_sat_s16(rt: i32, rs: i32) -> i32;

/// `Rd32=add(Rt32.h,Rs32.l):sat:<<16`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_RhRl_sat_s16(rt: i32, rs: i32) -> i32;

/// `Rd32=add(Rt32.l,Rs32.h):sat:<<16`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_RlRh_sat_s16(rt: i32, rs: i32) -> i32;

/// `Rd32=add(Rt32.l,Rs32.l):sat:<<16`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_RlRl_sat_s16(rt: i32, rs: i32) -> i32;

/// `Rd32=add(Rt32.l,Rs32.h):sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_RlRh_sat(rt: i32, rs: i32) -> i32;

/// `Rd32=add(Rt32.l,Rs32.l):sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_RlRl_sat(rt: i32, rs: i32) -> i32;
```

```rust
/// `Rd32=add(Rs32,Rt32):sat`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_add_RR_sat(rs: i32, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L1938).
