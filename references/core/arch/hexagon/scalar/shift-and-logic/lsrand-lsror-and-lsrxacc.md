# Hexagon scalar: logical right shift then AND, OR or XOR with `lsrand`, `lsror` and `lsrxacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `lsrand`

```rust
/// `Rxx32&=lsr(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lsrand_PI(rxx: i64, rss: i64, const IU6: u32) -> i64;

/// `Rx32&=lsr(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lsrand_RI(rx: i32, rs: i32, const IU5: u32) -> i32;

/// `Rxx32&=lsr(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lsrand_PR(rxx: i64, rss: i64, rt: i32) -> i64;

/// `Rx32&=lsr(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lsrand_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

## `lsror`

```rust
/// `Rxx32|=lsr(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lsror_PI(rxx: i64, rss: i64, const IU6: u32) -> i64;

/// `Rx32|=lsr(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lsror_RI(rx: i32, rs: i32, const IU5: u32) -> i32;

/// `Rxx32|=lsr(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lsror_PR(rxx: i64, rss: i64, rt: i32) -> i64;

/// `Rx32|=lsr(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lsror_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

## `lsrxacc`

```rust
/// `Rxx32^=lsr(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lsrxacc_PI(rxx: i64, rss: i64, const IU6: u32) -> i64;

/// `Rx32^=lsr(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lsrxacc_RI(rx: i32, rs: i32, const IU5: u32) -> i32;

/// `Rxx32^=lsr(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lsrxacc_PR(rxx: i64, rss: i64, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10087).
