# Hexagon scalar: arithmetic right shifts with `asr` and `asrrnd`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `asr`

```rust
/// `Rdd32=asr(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_asr_PI(rss: i64, const IU6: u32) -> i64;

/// `Rdd32=asr(Rss32,#u6):rnd`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_asr_PI_rnd(rss: i64, const IU6: u32) -> i64;

/// `Rd32=asr(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_asr_RI(rs: i32, const IU5: u32) -> i32;

/// `Rd32=asr(Rs32,#u5):rnd`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_asr_RI_rnd(rs: i32, const IU5: u32) -> i32;

/// `Rdd32=asr(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_asr_PR(rss: i64, rt: i32) -> i64;

/// `Rd32=asr(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_asr_RR(rs: i32, rt: i32) -> i32;
```

```rust
/// `Rd32=asr(Rs32,Rt32):sat`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_asr_RR_sat(rs: i32, rt: i32) -> i32;
```

## `asrrnd`

```rust
/// `Rdd32=asrrnd(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_P_asrrnd_PI(rss: i64, const IU6: u32) -> i64;

/// `Rd32=asrrnd(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_asrrnd_RI(rs: i32, const IU5: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L9232).
