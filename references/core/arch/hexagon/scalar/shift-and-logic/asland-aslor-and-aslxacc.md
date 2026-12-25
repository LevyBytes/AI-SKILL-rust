# Hexagon scalar: arithmetic left shift then AND, OR or XOR with `asland`, `aslor` and `aslxacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `asland`

```rust
/// `Rxx32&=asl(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_asland_PI(rxx: i64, rss: i64, const IU6: u32) -> i64;

/// `Rx32&=asl(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_asland_RI(rx: i32, rs: i32, const IU5: u32) -> i32;

/// `Rxx32&=asl(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_asland_PR(rxx: i64, rss: i64, rt: i32) -> i64;

/// `Rx32&=asl(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_asland_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

## `aslor`

```rust
/// `Rxx32|=asl(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_aslor_PI(rxx: i64, rss: i64, const IU6: u32) -> i64;

/// `Rx32|=asl(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_aslor_RI(rx: i32, rs: i32, const IU5: u32) -> i32;

/// `Rxx32|=asl(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_aslor_PR(rxx: i64, rss: i64, rt: i32) -> i64;

/// `Rx32|=asl(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_aslor_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

## `aslxacc`

```rust
/// `Rxx32^=asl(Rss32,#u6)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_aslxacc_PI(rxx: i64, rss: i64, const IU6: u32) -> i64;

/// `Rx32^=asl(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_aslxacc_RI(rx: i32, rs: i32, const IU5: u32) -> i32;

/// `Rxx32^=asl(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_aslxacc_PR(rxx: i64, rss: i64, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8909).
