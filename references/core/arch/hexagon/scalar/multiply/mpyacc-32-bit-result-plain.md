# Hexagon scalar: `mpyacc` into 32 bits, plain (`Q6_R_mpyacc_RhRl`)

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `mpyacc`

```rust
/// `Rx32+=mpy(Rs32.h,Rt32.h)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpyacc_RhRh(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32+=mpy(Rs32.h,Rt32.h):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpyacc_RhRh_s1(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32+=mpy(Rs32.h,Rt32.l)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpyacc_RhRl(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32+=mpy(Rs32.h,Rt32.l):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpyacc_RhRl_s1(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32+=mpy(Rs32.l,Rt32.h)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpyacc_RlRh(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32+=mpy(Rs32.l,Rt32.h):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpyacc_RlRh_s1(rx: i32, rs: i32, rt: i32) -> i32;
```

```rust
/// `Rx32+=mpy(Rs32.l,Rt32.l)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpyacc_RlRl(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32+=mpy(Rs32.l,Rt32.l):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpyacc_RlRl_s1(rx: i32, rs: i32, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L6152).
