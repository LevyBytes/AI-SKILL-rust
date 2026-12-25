# Hexagon scalar: logical left shift then AND, OR or XOR with `lsland`, `lslor` and `lslxacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `lsland`

```rust
/// `Rxx32&=lsl(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lsland_PR(rxx: i64, rss: i64, rt: i32) -> i64;

/// `Rx32&=lsl(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lsland_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

## `lslor`

```rust
/// `Rxx32|=lsl(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lslor_PR(rxx: i64, rss: i64, rt: i32) -> i64;

/// `Rx32|=lsl(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lslor_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

## `lslxacc`

```rust
/// `Rxx32^=lsl(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lslxacc_PR(rxx: i64, rss: i64, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L9939).
