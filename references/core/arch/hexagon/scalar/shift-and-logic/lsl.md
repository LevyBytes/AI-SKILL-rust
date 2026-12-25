# Hexagon scalar: logical left shifts by a register with `lsl`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `lsl`

```rust
/// `Rdd32=lsl(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_lsl_PR(rss: i64, rt: i32) -> i64;

/// `Rd32=lsl(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lsl_RR(rs: i32, rt: i32) -> i32;

/// `Rd32=lsl(#s6,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_lsl_IR(const IS6: i32, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L9917).
