# Hexagon scalar: joining halves with `combine`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `combine`

```rust
/// `Rd32=combine(Rt32.h,Rs32.h)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_combine_RhRh(rt: i32, rs: i32) -> i32;

/// `Rd32=combine(Rt32.h,Rs32.l)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_combine_RhRl(rt: i32, rs: i32) -> i32;

/// `Rd32=combine(Rt32.l,Rs32.h)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_combine_RlRh(rt: i32, rs: i32) -> i32;

/// `Rd32=combine(Rt32.l,Rs32.l)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_combine_RlRl(rt: i32, rs: i32) -> i32;

/// `Rdd32=combine(#s8,#S8)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_P_combine_II(const IS8: i32, const IS8_2: i32) -> i64;

/// `Rdd32=combine(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_P_combine_RR(rs: i32, rt: i32) -> i64;
```

```rust
/// `Rdd32=combine(#s8,Rs32)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_P_combine_IR(const IS8: i32, rs: i32) -> i64;

/// `Rdd32=combine(Rs32,#s8)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_P_combine_RI(rs: i32, const IS8: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2140).
