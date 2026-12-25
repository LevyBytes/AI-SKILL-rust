# Hexagon scalar: double-precision multiply steps with `dfmpyfix`, `dfmpyll`, `dfmpylhacc` and `dfmpyhhacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `dfmpyfix`

```rust
/// `Rdd32=dfmpyfix(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
/// Requires: V67
pub unsafe fn Q6_P_dfmpyfix_PP(rss: f64, rtt: f64) -> f64;
```

## `dfmpyll`

```rust
/// `Rdd32=dfmpyll(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
/// Requires: V67
pub unsafe fn Q6_P_dfmpyll_PP(rss: f64, rtt: f64) -> f64;
```

## `dfmpylhacc`

```rust
/// `Rxx32+=dfmpylh(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
/// Requires: V67
pub unsafe fn Q6_P_dfmpylhacc_PP(rxx: f64, rss: f64, rtt: f64) -> f64;
```

## `dfmpyhhacc`

```rust
/// `Rxx32+=dfmpyhh(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
/// Requires: V67
pub unsafe fn Q6_P_dfmpyhhacc_PP(rxx: f64, rss: f64, rtt: f64) -> f64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11829).
