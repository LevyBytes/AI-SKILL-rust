# Hexagon scalar: bitwise `and`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `and`

```rust
/// `Rd32=and(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_and_RR(rs: i32, rt: i32) -> i32;

/// `Rd32=and(Rs32,#s10)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_and_RI(rs: i32, const IS10: i32) -> i32;

/// `Rdd32=and(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_and_PP(rss: i64, rtt: i64) -> i64;

/// `Rd32=and(Rt32,~Rs32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_and_RnR(rt: i32, rs: i32) -> i32;

/// `Rdd32=and(Rtt32,~Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_and_PnP(rtt: i64, rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2083).
