# Hexagon scalar: packed unsigned subtraction with `vsubub` and `vsubuh`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vsubub`

```rust
/// `Rdd32=vsubub(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vsubub_PP(rtt: i64, rss: i64) -> i64;

/// `Rdd32=vsubub(Rtt32,Rss32):sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vsubub_PP_sat(rtt: i64, rss: i64) -> i64;
```

## `vsubuh`

```rust
/// `Rd32=vsubuh(Rt32,Rs32):sat`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_vsubuh_RR_sat(rt: i32, rs: i32) -> i32;

/// `Rdd32=vsubuh(Rtt32,Rss32):sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vsubuh_PP_sat(rtt: i64, rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3480).
