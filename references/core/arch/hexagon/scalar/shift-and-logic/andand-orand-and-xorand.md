# Hexagon scalar: logic result ANDed into a register with `andand`, `orand` and `xorand`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `andand`

```rust
/// `Rx32&=and(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_andand_RR(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32&=and(Rs32,~Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_andand_RnR(rx: i32, rs: i32, rt: i32) -> i32;
```

## `orand`

```rust
/// `Rx32&=or(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_orand_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

## `xorand`

```rust
/// `Rx32&=xor(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_xorand_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8365).
