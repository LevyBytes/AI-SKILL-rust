# Hexagon scalar: `sub` with a 32-bit result, plain (`Q6_R_sub_RR`, `Q6_R_sub_IR`, `Q6_R_sub_RhRl_s16`)

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `sub`

```rust
/// `Rd32=sub(Rt32,Rs32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_sub_RR(rt: i32, rs: i32) -> i32;

/// `Rd32=sub(Rt32.h,Rs32.h):<<16`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sub_RhRh_s16(rt: i32, rs: i32) -> i32;

/// `Rd32=sub(Rt32.h,Rs32.l):<<16`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sub_RhRl_s16(rt: i32, rs: i32) -> i32;

/// `Rd32=sub(Rt32.l,Rs32.h):<<16`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sub_RlRh_s16(rt: i32, rs: i32) -> i32;

/// `Rd32=sub(Rt32.l,Rs32.l):<<16`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sub_RlRl_s16(rt: i32, rs: i32) -> i32;

/// `Rd32=sub(Rt32.l,Rs32.h)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sub_RlRh(rt: i32, rs: i32) -> i32;
```

```rust
/// `Rd32=sub(Rt32.l,Rs32.l)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sub_RlRl(rt: i32, rs: i32) -> i32;

/// `Rd32=sub(#s10,Rs32)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_sub_IR(const IS10: i32, rs: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2453).
