# Hexagon scalar: `add` with a 64-bit result (`Q6_P_add_PP`, `Q6_P_add_PP_sat`, `Q6_P_add_RP`)

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `add`

```rust
/// `Rdd32=add(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_add_PP(rss: i64, rtt: i64) -> i64;

/// `Rdd32=add(Rss32,Rtt32):sat`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_add_PP_sat(rss: i64, rtt: i64) -> i64;

/// `Rdd32=add(Rs32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT0123
pub unsafe fn Q6_P_add_RP(rs: i32, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2039).
