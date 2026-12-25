# Hexagon scalar: packed signed averages with `vavgh` and `vavgw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vavgh`

```rust
/// `Rd32=vavgh(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_vavgh_RR(rs: i32, rt: i32) -> i32;

/// `Rd32=vavgh(Rs32,Rt32):rnd`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_vavgh_RR_rnd(rs: i32, rt: i32) -> i32;

/// `Rdd32=vavgh(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vavgh_PP(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vavgh(Rss32,Rtt32):crnd`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vavgh_PP_crnd(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vavgh(Rss32,Rtt32):rnd`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vavgh_PP_rnd(rss: i64, rtt: i64) -> i64;
```

## `vavgw`

```rust
/// `Rdd32=vavgw(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vavgw_PP(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vavgw(Rss32,Rtt32):crnd`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vavgw_PP_crnd(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vavgw(Rss32,Rtt32):rnd`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vavgw_PP_rnd(rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2664).
