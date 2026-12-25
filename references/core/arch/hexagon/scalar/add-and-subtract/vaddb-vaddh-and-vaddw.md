# Hexagon scalar: packed addition with `vaddb`, `vaddh` and `vaddw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vaddb`

```rust
/// `Rdd32=vaddb(Rss32,Rtt32)`
///
/// Instruction Type: MAPPING
/// Execution Slots: SLOT0123
pub unsafe fn Q6_P_vaddb_PP(rss: i64, rtt: i64) -> i64;
```

## `vaddh`

```rust
/// `Rd32=vaddh(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_vaddh_RR(rs: i32, rt: i32) -> i32;

/// `Rd32=vaddh(Rs32,Rt32):sat`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_vaddh_RR_sat(rs: i32, rt: i32) -> i32;

/// `Rdd32=vaddh(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vaddh_PP(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vaddh(Rss32,Rtt32):sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vaddh_PP_sat(rss: i64, rtt: i64) -> i64;
```

## `vaddw`

```rust
/// `Rdd32=vaddw(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vaddw_PP(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vaddw(Rss32,Rtt32):sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vaddw_PP_sat(rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2886).
