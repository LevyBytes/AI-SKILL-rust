# Hexagon scalar: `mpynac` from 32 bits, saturating (`Q6_R_mpynac_RhRl_sat`, `Q6_R_mpynac_RR_s1_sat`)

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `mpynac`

```rust
/// `Rx32-=mpy(Rs32.h,Rt32.h):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpynac_RhRh_sat(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32-=mpy(Rs32.h,Rt32.h):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpynac_RhRh_s1_sat(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32-=mpy(Rs32.h,Rt32.l):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpynac_RhRl_sat(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32-=mpy(Rs32.h,Rt32.l):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpynac_RhRl_s1_sat(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32-=mpy(Rs32.l,Rt32.h):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpynac_RlRh_sat(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32-=mpy(Rs32.l,Rt32.h):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpynac_RlRh_s1_sat(rx: i32, rs: i32, rt: i32) -> i32;
```

```rust
/// `Rx32-=mpy(Rs32.l,Rt32.l):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpynac_RlRl_sat(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32-=mpy(Rs32.l,Rt32.l):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpynac_RlRl_s1_sat(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32-=mpy(Rs32,Rt32):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpynac_RR_s1_sat(rx: i32, rs: i32, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L6504).
