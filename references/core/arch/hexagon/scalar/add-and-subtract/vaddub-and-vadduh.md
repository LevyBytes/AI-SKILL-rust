# Hexagon scalar: packed unsigned addition with `vaddub` and `vadduh`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vaddub`

```rust
/// `Rdd32=vaddub(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vaddub_PP(rss: i64, rtt: i64) -> i64;

/// `Rdd32=vaddub(Rss32,Rtt32):sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vaddub_PP_sat(rss: i64, rtt: i64) -> i64;
```

## `vadduh`

```rust
/// `Rd32=vadduh(Rs32,Rt32):sat`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_vadduh_RR_sat(rs: i32, rt: i32) -> i32;

/// `Rdd32=vadduh(Rss32,Rtt32):sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vadduh_PP_sat(rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2919).
