# Hexagon scalar: packed absolute differences with `vabsdiffb`, `vabsdiffub`, `vabsdiffh` and `vabsdiffw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vabsdiffb`

```rust
/// `Rdd32=vabsdiffb(Rtt32,Rss32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
/// Requires: V62
pub unsafe fn Q6_P_vabsdiffb_PP(rtt: i64, rss: i64) -> i64;
```

## `vabsdiffub`

```rust
/// `Rdd32=vabsdiffub(Rtt32,Rss32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
/// Requires: V62
pub unsafe fn Q6_P_vabsdiffub_PP(rtt: i64, rss: i64) -> i64;
```

## `vabsdiffh`

```rust
/// `Rdd32=vabsdiffh(Rtt32,Rss32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vabsdiffh_PP(rtt: i64, rss: i64) -> i64;
```

## `vabsdiffw`

```rust
/// `Rdd32=vabsdiffw(Rtt32,Rss32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vabsdiffw_PP(rtt: i64, rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11613).
