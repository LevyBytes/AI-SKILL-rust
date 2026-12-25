# Hexagon scalar: `mpy` with a 32-bit result, saturating (`Q6_R_mpy_RR_s1_sat`, `Q6_R_mpy_RRh_s1_sat`, `Q6_R_mpy_RhRl_sat`)

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `mpy`

```rust
/// `Rd32=mpy(Rs32,Rt32.h):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RRh_s1_sat(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32,Rt32.l):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RRl_s1_sat(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32.h,Rt32.h):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RhRh_sat(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32.h,Rt32.h):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RhRh_s1_sat(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32.h,Rt32.l):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RhRl_sat(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32.h,Rt32.l):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RhRl_s1_sat(rs: i32, rt: i32) -> i32;
```

```rust
/// `Rd32=mpy(Rs32.l,Rt32.h):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RlRh_sat(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32.l,Rt32.h):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RlRh_s1_sat(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32.l,Rt32.l):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RlRl_sat(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32.l,Rt32.l):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RlRl_s1_sat(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32,Rt32):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RR_s1_sat(rs: i32, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5730).
