# Hexagon scalar: `mpy` with a 32-bit result, plain (`Q6_R_mpy_RR`, `Q6_R_mpy_RhRl`, `Q6_R_mpy_RhRl_s1`)

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `mpy`

```rust
/// `Rd32=mpy(Rs32.h,Rt32.h)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RhRh(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32.h,Rt32.h):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RhRh_s1(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32.h,Rt32.l)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RhRl(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32.h,Rt32.l):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RhRl_s1(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32.l,Rt32.h)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RlRh(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32.l,Rt32.h):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RlRh_s1(rs: i32, rt: i32) -> i32;
```

```rust
/// `Rd32=mpy(Rs32.l,Rt32.l)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RlRl(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32.l,Rt32.l):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RlRl_s1(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RR(rs: i32, rt: i32) -> i32;

/// `Rd32=mpy(Rs32,Rt32):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpy_RR_s1(rs: i32, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L6328).
