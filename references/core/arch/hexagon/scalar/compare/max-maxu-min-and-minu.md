# Hexagon scalar: minimum and maximum of registers with `max`, `maxu`, `min` and `minu`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `max`

```rust
/// `Rd32=max(Rs32,Rt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_max_RR(rs: i32, rt: i32) -> i32;

/// `Rdd32=max(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_max_PP(rss: i64, rtt: i64) -> i64;
```

## `maxu`

```rust
/// `Rd32=maxu(Rs32,Rt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_maxu_RR(rs: i32, rt: i32) -> i32;

/// `Rdd32=maxu(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_maxu_PP(rss: i64, rtt: i64) -> i64;
```

## `min`

```rust
/// `Rd32=min(Rt32,Rs32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_min_RR(rt: i32, rs: i32) -> i32;

/// `Rdd32=min(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_min_PP(rtt: i64, rss: i64) -> i64;
```

## `minu`

```rust
/// `Rd32=minu(Rt32,Rs32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_minu_RR(rt: i32, rs: i32) -> i32;

/// `Rdd32=minu(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_minu_PP(rtt: i64, rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2209).
