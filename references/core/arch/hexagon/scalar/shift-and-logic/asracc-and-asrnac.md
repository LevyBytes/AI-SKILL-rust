# Hexagon scalar: arithmetic right shift then add or subtract with `asracc` and `asrnac`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `asracc`

```rust
/// `Rxx32+=asr(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_asracc_PI(rxx: i64, rss: i64, const IU6: u32) -> i64;

/// `Rx32+=asr(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_asracc_RI(rx: i32, rs: i32, const IU5: u32) -> i32;

/// `Rxx32+=asr(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_asracc_PR(rxx: i64, rss: i64, rt: i32) -> i64;

/// `Rx32+=asr(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_asracc_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

## `asrnac`

```rust
/// `Rxx32-=asr(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_asrnac_PI(rxx: i64, rss: i64, const IU6: u32) -> i64;

/// `Rx32-=asr(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_asrnac_RI(rx: i32, rs: i32, const IU5: u32) -> i32;

/// `Rxx32-=asr(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_asrnac_PR(rxx: i64, rss: i64, rt: i32) -> i64;

/// `Rx32-=asr(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_asrnac_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L9245).
