# Hexagon scalar: logic result ORed into a register with `andor`, `oror`, `xoror` and `or_and`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `andor`

```rust
/// `Rx32|=and(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_andor_RR(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32|=and(Rs32,~Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_andor_RnR(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32|=and(Rs32,#s10)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_andor_RI(rx: i32, rs: i32, const IS10: i32) -> i32;
```

## `oror`

```rust
/// `Rx32|=or(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_oror_RR(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32|=or(Rs32,#s10)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_oror_RI(rx: i32, rs: i32, const IS10: i32) -> i32;
```

## `xoror`

```rust
/// `Rx32|=xor(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_xoror_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

## `or_and`

```rust
/// `Rx32=or(Ru32,and(Rx32,#s10))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_or_and_RRI(ru: i32, rx: i32, const IS10: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8539).
