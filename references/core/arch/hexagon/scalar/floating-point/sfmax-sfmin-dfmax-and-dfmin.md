# Hexagon scalar: floating-point minimum and maximum with `sfmax`, `sfmin`, `dfmax` and `dfmin`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `sfmax`

```rust
/// `Rd32=sfmax(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sfmax_RR(rs: f32, rt: f32) -> f32;
```

## `sfmin`

```rust
/// `Rd32=sfmin(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sfmin_RR(rs: f32, rt: f32) -> f32;
```

## `dfmax`

```rust
/// `Rdd32=dfmax(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
/// Requires: V67
pub unsafe fn Q6_P_dfmax_PP(rss: f64, rtt: f64) -> f64;
```

## `dfmin`

```rust
/// `Rdd32=dfmin(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
/// Requires: V67
pub unsafe fn Q6_P_dfmin_PP(rss: f64, rtt: f64) -> f64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5354).
