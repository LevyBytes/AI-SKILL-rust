# Hexagon scalar: even halfword products with `vmpyeh` and `vmpyehacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vmpyeh`

```rust
/// `Rdd32=vmpyeh(Rss32,Rtt32):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpyeh_PP_sat(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vmpyeh(Rss32,Rtt32):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpyeh_PP_s1_sat(rss: i64, rtt: i64) -> i64;
```

## `vmpyehacc`

```rust
/// `Rxx32+=vmpyeh(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpyehacc_PP(rxx: i64, rss: i64, rtt: i64) -> i64;

/// `Rxx32+=vmpyeh(Rss32,Rtt32):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpyehacc_PP_sat(rxx: i64, rss: i64, rtt: i64) -> i64;

/// `Rxx32+=vmpyeh(Rss32,Rtt32):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpyehacc_PP_s1_sat(rxx: i64, rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8101).
