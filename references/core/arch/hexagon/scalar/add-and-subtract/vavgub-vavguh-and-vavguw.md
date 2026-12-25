# Hexagon scalar: packed unsigned averages with `vavgub`, `vavguh` and `vavguw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vavgub`

```rust
/// `Rdd32=vavgub(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vavgub_PP(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vavgub(Rss32,Rtt32):rnd`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vavgub_PP_rnd(rss: i64, rtt: i64) -> i64;
```

## `vavguh`

```rust
/// `Rdd32=vavguh(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vavguh_PP(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vavguh(Rss32,Rtt32):rnd`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vavguh_PP_rnd(rss: i64, rtt: i64) -> i64;
```

## `vavguw`

```rust
/// `Rdd32=vavguw(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vavguw_PP(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vavguw(Rss32,Rtt32):rnd`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vavguw_PP_rnd(rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3007).
