# Hexagon scalar: packed subtraction with `vsubb`, `vsubh` and `vsubw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vsubb`

```rust
/// `Rdd32=vsubb(Rss32,Rtt32)`
///
/// Instruction Type: MAPPING
/// Execution Slots: SLOT0123
pub unsafe fn Q6_P_vsubb_PP(rss: i64, rtt: i64) -> i64;
```

## `vsubh`

```rust
/// `Rd32=vsubh(Rt32,Rs32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_vsubh_RR(rt: i32, rs: i32) -> i32;

/// `Rd32=vsubh(Rt32,Rs32):sat`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_vsubh_RR_sat(rt: i32, rs: i32) -> i32;

/// `Rdd32=vsubh(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vsubh_PP(rtt: i64, rss: i64) -> i64;

/// `Rdd32=vsubh(Rtt32,Rss32):sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vsubh_PP_sat(rtt: i64, rss: i64) -> i64;
```

## `vsubw`

```rust
/// `Rdd32=vsubw(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vsubw_PP(rtt: i64, rss: i64) -> i64;

/// `Rdd32=vsubw(Rtt32,Rss32):sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vsubw_PP_sat(rtt: i64, rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3447).
