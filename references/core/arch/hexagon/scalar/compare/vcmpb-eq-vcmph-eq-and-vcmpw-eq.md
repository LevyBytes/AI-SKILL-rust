# Hexagon scalar: packed equality with `vcmpb_eq`, `vcmph_eq` and `vcmpw_eq`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vcmpb_eq`

```rust
/// `Pd4=vcmpb.eq(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmpb_eq_PP(rss: i64, rtt: i64) -> i32;

/// `Pd4=vcmpb.eq(Rss32,#u8)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmpb_eq_PI(rss: i64, const IU8: u32) -> i32;
```

## `vcmph_eq`

```rust
/// `Pd4=vcmph.eq(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmph_eq_PP(rss: i64, rtt: i64) -> i32;

/// `Pd4=vcmph.eq(Rss32,#s8)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmph_eq_PI(rss: i64, const IS8: i32) -> i32;
```

## `vcmpw_eq`

```rust
/// `Pd4=vcmpw.eq(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmpw_eq_PP(rss: i64, rtt: i64) -> i32;

/// `Pd4=vcmpw.eq(Rss32,#s8)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_vcmpw_eq_PI(rss: i64, const IS8: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3106).
