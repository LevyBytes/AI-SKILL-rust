# Hexagon scalar: packed negative averages with `vnavgh` and `vnavgw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vnavgh`

```rust
/// `Rd32=vnavgh(Rt32,Rs32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_vnavgh_RR(rt: i32, rs: i32) -> i32;

/// `Rdd32=vnavgh(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vnavgh_PP(rtt: i64, rss: i64) -> i64;

/// `Rdd32=vnavgh(Rtt32,Rss32):crnd:sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vnavgh_PP_crnd_sat(rtt: i64, rss: i64) -> i64;

/// `Rdd32=vnavgh(Rtt32,Rss32):rnd:sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vnavgh_PP_rnd_sat(rtt: i64, rss: i64) -> i64;
```

## `vnavgw`

```rust
/// `Rdd32=vnavgw(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vnavgw_PP(rtt: i64, rss: i64) -> i64;

/// `Rdd32=vnavgw(Rtt32,Rss32):crnd:sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vnavgw_PP_crnd_sat(rtt: i64, rss: i64) -> i64;

/// `Rdd32=vnavgw(Rtt32,Rss32):rnd:sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vnavgw_PP_rnd_sat(rtt: i64, rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2686).
