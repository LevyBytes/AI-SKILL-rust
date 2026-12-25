# Hexagon scalar: logic result XORed into a register with `andxacc`, `orxacc` and `xorxacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `andxacc`

```rust
/// `Rx32^=and(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_andxacc_RR(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32^=and(Rs32,~Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_andxacc_RnR(rx: i32, rs: i32, rt: i32) -> i32;
```

## `orxacc`

```rust
/// `Rx32^=or(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_orxacc_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

## `xorxacc`

```rust
/// `Rx32^=xor(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_xorxacc_RR(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rxx32^=xor(Rss32,Rtt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_xorxacc_PP(rxx: i64, rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8715).
