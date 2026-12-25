# Hexagon scalar: words by even or odd unsigned halfwords with `vmpyweuh` and `vmpywouh`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vmpyweuh`

```rust
/// `Rdd32=vmpyweuh(Rss32,Rtt32):rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpyweuh_PP_rnd_sat(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vmpyweuh(Rss32,Rtt32):<<1:rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpyweuh_PP_s1_rnd_sat(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vmpyweuh(Rss32,Rtt32):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpyweuh_PP_sat(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vmpyweuh(Rss32,Rtt32):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpyweuh_PP_s1_sat(rss: i64, rtt: i64) -> i64;
```

## `vmpywouh`

```rust
/// `Rdd32=vmpywouh(Rss32,Rtt32):rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpywouh_PP_rnd_sat(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vmpywouh(Rss32,Rtt32):<<1:rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpywouh_PP_s1_rnd_sat(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vmpywouh(Rss32,Rtt32):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpywouh_PP_sat(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vmpywouh(Rss32,Rtt32):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpywouh_PP_s1_sat(rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L6108).
