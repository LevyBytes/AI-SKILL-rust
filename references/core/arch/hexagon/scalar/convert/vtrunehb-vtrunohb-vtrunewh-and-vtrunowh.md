# Hexagon scalar: packed truncation with `vtrunehb`, `vtrunohb`, `vtrunewh` and `vtrunowh`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vtrunehb`

```rust
/// `Rd32=vtrunehb(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vtrunehb_P(rss: i64) -> i32;

/// `Rdd32=vtrunehb(Rss32,Rtt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
/// Requires: V62
pub unsafe fn Q6_P_vtrunehb_PP(rss: i64, rtt: i64) -> i64;
```

## `vtrunohb`

```rust
/// `Rd32=vtrunohb(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vtrunohb_P(rss: i64) -> i32;

/// `Rdd32=vtrunohb(Rss32,Rtt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
/// Requires: V62
pub unsafe fn Q6_P_vtrunohb_PP(rss: i64, rtt: i64) -> i64;
```

## `vtrunewh`

```rust
/// `Rdd32=vtrunewh(Rss32,Rtt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vtrunewh_PP(rss: i64, rtt: i64) -> i64;
```

## `vtrunowh`

```rust
/// `Rdd32=vtrunowh(Rss32,Rtt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vtrunowh_PP(rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10836).
