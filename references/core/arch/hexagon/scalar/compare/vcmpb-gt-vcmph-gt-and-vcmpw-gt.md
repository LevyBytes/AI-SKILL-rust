# Hexagon scalar: packed signed ordering with `vcmpb_gt`, `vcmph_gt` and `vcmpw_gt`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vcmpb_gt`

```rust
/// `Pd4=vcmpb.gt(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmpb_gt_PP(rss: i64, rtt: i64) -> i32;

/// `Pd4=vcmpb.gt(Rss32,#s8)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmpb_gt_PI(rss: i64, const IS8: i32) -> i32;
```

## `vcmph_gt`

```rust
/// `Pd4=vcmph.gt(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmph_gt_PP(rss: i64, rtt: i64) -> i32;

/// `Pd4=vcmph.gt(Rss32,#s8)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmph_gt_PI(rss: i64, const IS8: i32) -> i32;
```

## `vcmpw_gt`

```rust
/// `Pd4=vcmpw.gt(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmpw_gt_PP(rss: i64, rtt: i64) -> i32;

/// `Pd4=vcmpw.gt(Rss32,#s8)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmpw_gt_PI(rss: i64, const IS8: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3992).
