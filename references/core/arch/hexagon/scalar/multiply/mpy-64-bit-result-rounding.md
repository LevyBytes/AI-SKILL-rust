# Hexagon scalar: `mpy` with a 64-bit result, rounding (`Q6_P_mpy_RhRl_rnd`)

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `mpy`

```rust
/// `Rdd32=mpy(Rs32.h,Rt32.h):rnd`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpy_RhRh_rnd(rs: i32, rt: i32) -> i64;

/// `Rdd32=mpy(Rs32.h,Rt32.h):<<1:rnd`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpy_RhRh_s1_rnd(rs: i32, rt: i32) -> i64;

/// `Rdd32=mpy(Rs32.h,Rt32.l):rnd`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpy_RhRl_rnd(rs: i32, rt: i32) -> i64;

/// `Rdd32=mpy(Rs32.h,Rt32.l):<<1:rnd`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpy_RhRl_s1_rnd(rs: i32, rt: i32) -> i64;

/// `Rdd32=mpy(Rs32.l,Rt32.h):rnd`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpy_RlRh_rnd(rs: i32, rt: i32) -> i64;

/// `Rdd32=mpy(Rs32.l,Rt32.h):<<1:rnd`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpy_RlRh_s1_rnd(rs: i32, rt: i32) -> i64;
```

```rust
/// `Rdd32=mpy(Rs32.l,Rt32.l):rnd`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpy_RlRl_rnd(rs: i32, rt: i32) -> i64;

/// `Rdd32=mpy(Rs32.l,Rt32.l):<<1:rnd`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpy_RlRl_s1_rnd(rs: i32, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L7153).
