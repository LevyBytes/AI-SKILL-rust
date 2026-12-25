# Hexagon scalar: bitwise `xor` and `not`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `xor`

```rust
/// `Rd32=xor(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_xor_RR(rs: i32, rt: i32) -> i32;

/// `Rdd32=xor(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_xor_PP(rss: i64, rtt: i64) -> i64;
```

## `not`

```rust
/// `Rd32=not(Rs32)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_not_R(rs: i32) -> i32;

/// `Rdd32=not(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_not_P(rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3535).
