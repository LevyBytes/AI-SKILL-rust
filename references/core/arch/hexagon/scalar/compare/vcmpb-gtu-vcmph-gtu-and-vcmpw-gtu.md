# Hexagon scalar: packed unsigned ordering with `vcmpb_gtu`, `vcmph_gtu` and `vcmpw_gtu`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vcmpb_gtu`

```rust
/// `Pd4=vcmpb.gtu(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmpb_gtu_PP(rss: i64, rtt: i64) -> i32;

/// `Pd4=vcmpb.gtu(Rss32,#u7)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmpb_gtu_PI(rss: i64, const IU7: u32) -> i32;
```

## `vcmph_gtu`

```rust
/// `Pd4=vcmph.gtu(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmph_gtu_PP(rss: i64, rtt: i64) -> i32;

/// `Pd4=vcmph.gtu(Rss32,#u7)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmph_gtu_PI(rss: i64, const IU7: u32) -> i32;
```

## `vcmpw_gtu`

```rust
/// `Pd4=vcmpw.gtu(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmpw_gtu_PP(rss: i64, rtt: i64) -> i32;

/// `Pd4=vcmpw.gtu(Rss32,#u7)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmpw_gtu_PI(rss: i64, const IU7: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3117).
