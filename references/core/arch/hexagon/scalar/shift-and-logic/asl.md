# Hexagon scalar: arithmetic left shifts with `asl`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `asl`

```rust
/// `Rdd32=asl(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_asl_PI(rss: i64, const IU6: u32) -> i64;

/// `Rd32=asl(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_asl_RI(rs: i32, const IU5: u32) -> i32;

/// `Rd32=asl(Rs32,#u5):sat`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_asl_RI_sat(rs: i32, const IU5: u32) -> i32;

/// `Rdd32=asl(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_asl_PR(rss: i64, rt: i32) -> i64;

/// `Rd32=asl(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_asl_RR(rs: i32, rt: i32) -> i32;

/// `Rd32=asl(Rs32,Rt32):sat`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_asl_RR_sat(rs: i32, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8883).
