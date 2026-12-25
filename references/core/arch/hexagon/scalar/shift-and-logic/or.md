# Hexagon scalar: bitwise `or`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `or`

```rust
/// `Rd32=or(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_or_RR(rs: i32, rt: i32) -> i32;

/// `Rd32=or(Rs32,#s10)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_or_RI(rs: i32, const IS10: i32) -> i32;

/// `Rdd32=or(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_or_PP(rss: i64, rtt: i64) -> i64;

/// `Rd32=or(Rt32,~Rs32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_or_RnR(rt: i32, rs: i32) -> i32;

/// `Rdd32=or(Rtt32,~Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_or_PnP(rtt: i64, rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2352).
