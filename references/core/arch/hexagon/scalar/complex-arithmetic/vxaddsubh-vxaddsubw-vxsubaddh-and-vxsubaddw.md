# Hexagon scalar: cross add and subtract with `vxaddsubh`, `vxaddsubw`, `vxsubaddh` and `vxsubaddw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vxaddsubh`

```rust
/// `Rdd32=vxaddsubh(Rss32,Rtt32):sat`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vxaddsubh_PP_sat(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vxaddsubh(Rss32,Rtt32):rnd:>>1:sat`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vxaddsubh_PP_rnd_rs1_sat(rss: i64, rtt: i64) -> i64;
```

## `vxaddsubw`

```rust
/// `Rdd32=vxaddsubw(Rss32,Rtt32):sat`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vxaddsubw_PP_sat(rss: i64, rtt: i64) -> i64;
```

## `vxsubaddh`

```rust
/// `Rdd32=vxsubaddh(Rss32,Rtt32):sat`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vxsubaddh_PP_sat(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vxsubaddh(Rss32,Rtt32):rnd:>>1:sat`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vxsubaddh_PP_rnd_rs1_sat(rss: i64, rtt: i64) -> i64;
```

## `vxsubaddw`

```rust
/// `Rdd32=vxsubaddw(Rss32,Rtt32):sat`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vxsubaddw_PP_sat(rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11238).
