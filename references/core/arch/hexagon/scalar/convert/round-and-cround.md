# Hexagon scalar: rounding with `round` and `cround`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `round`

```rust
/// `Rd32=round(Rss32):sat`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_round_P_sat(rss: i64) -> i32;

/// `Rd32=round(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_round_RI(rs: i32, const IU5: u32) -> i32;

/// `Rd32=round(Rs32,#u5):sat`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_round_RI_sat(rs: i32, const IU5: u32) -> i32;

/// `Rd32=round(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_round_RR(rs: i32, rt: i32) -> i32;

/// `Rd32=round(Rs32,Rt32):sat`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_round_RR_sat(rs: i32, rt: i32) -> i32;
```

## `cround`

```rust
/// `Rd32=cround(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_cround_RI(rs: i32, const IU5: u32) -> i32;

/// `Rd32=cround(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_cround_RR(rs: i32, rt: i32) -> i32;

/// `Rdd32=cround(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
/// Requires: V67, Audio
pub unsafe fn Q6_P_cround_PI(rss: i64, const IU6: u32) -> i64;

/// `Rdd32=cround(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
/// Requires: V67, Audio
pub unsafe fn Q6_P_cround_PR(rss: i64, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2387).
