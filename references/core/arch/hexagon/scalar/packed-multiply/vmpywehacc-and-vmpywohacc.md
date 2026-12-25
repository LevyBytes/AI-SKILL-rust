# Hexagon scalar: accumulating words by even or odd signed halfwords with `vmpywehacc` and `vmpywohacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vmpywehacc`

```rust
/// `Rxx32+=vmpyweh(Rss32,Rtt32):rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpywehacc_PP_rnd_sat(rxx: i64, rss: i64, rtt: i64) -> i64;

/// `Rxx32+=vmpyweh(Rss32,Rtt32):<<1:rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpywehacc_PP_s1_rnd_sat(rxx: i64, rss: i64, rtt: i64) -> i64;

/// `Rxx32+=vmpyweh(Rss32,Rtt32):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpywehacc_PP_sat(rxx: i64, rss: i64, rtt: i64) -> i64;

/// `Rxx32+=vmpyweh(Rss32,Rtt32):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpywehacc_PP_s1_sat(rxx: i64, rss: i64, rtt: i64) -> i64;
```

## `vmpywohacc`

```rust
/// `Rxx32+=vmpywoh(Rss32,Rtt32):rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpywohacc_PP_rnd_sat(rxx: i64, rss: i64, rtt: i64) -> i64;

/// `Rxx32+=vmpywoh(Rss32,Rtt32):<<1:rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpywohacc_PP_s1_rnd_sat(rxx: i64, rss: i64, rtt: i64) -> i64;

/// `Rxx32+=vmpywoh(Rss32,Rtt32):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpywohacc_PP_sat(rxx: i64, rss: i64, rtt: i64) -> i64;

/// `Rxx32+=vmpywoh(Rss32,Rtt32):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpywohacc_PP_s1_sat(rxx: i64, rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5844).
