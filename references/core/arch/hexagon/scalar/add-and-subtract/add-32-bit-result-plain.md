# Hexagon scalar: `add` with a 32-bit result, plain (`Q6_R_add_RR`, `Q6_R_add_RI`, `Q6_R_add_RhRl_s16`)

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `add`

```rust
/// `Rd32=add(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_add_RR(rs: i32, rt: i32) -> i32;

/// `Rd32=add(Rt32.h,Rs32.h):<<16`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_RhRh_s16(rt: i32, rs: i32) -> i32;

/// `Rd32=add(Rt32.h,Rs32.l):<<16`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_RhRl_s16(rt: i32, rs: i32) -> i32;

/// `Rd32=add(Rt32.l,Rs32.h):<<16`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_RlRh_s16(rt: i32, rs: i32) -> i32;

/// `Rd32=add(Rt32.l,Rs32.l):<<16`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_RlRl_s16(rt: i32, rs: i32) -> i32;

/// `Rd32=add(Rt32.l,Rs32.h)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_RlRh(rt: i32, rs: i32) -> i32;
```

```rust
/// `Rd32=add(Rt32.l,Rs32.l)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_add_RlRl(rt: i32, rs: i32) -> i32;

/// `Rd32=add(Rs32,#s16)`
///
/// Instruction Type: ALU32_ADDI
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_add_RI(rs: i32, const IS16: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L1883).
