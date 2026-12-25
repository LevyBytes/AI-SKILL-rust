# Hexagon scalar: logical right shift then add or subtract with `lsracc` and `lsrnac`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `lsracc`

```rust
/// `Rxx32+=lsr(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lsracc_PI(rxx: i64, rss: i64, const IU6: u32) -> i64;

/// `Rx32+=lsr(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lsracc_RI(rx: i32, rs: i32, const IU5: u32) -> i32;

/// `Rxx32+=lsr(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lsracc_PR(rxx: i64, rss: i64, rt: i32) -> i64;

/// `Rx32+=lsr(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lsracc_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

## `lsrnac`

```rust
/// `Rxx32-=lsr(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lsrnac_PI(rxx: i64, rss: i64, const IU6: u32) -> i64;

/// `Rx32-=lsr(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lsrnac_RI(rx: i32, rs: i32, const IU5: u32) -> i32;

/// `Rxx32-=lsr(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lsrnac_PR(rxx: i64, rss: i64, rt: i32) -> i64;

/// `Rx32-=lsr(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lsrnac_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10074).
