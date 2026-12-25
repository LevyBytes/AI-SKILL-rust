# Hexagon scalar: adding to or subtracting from an accumulator with `addacc`, `subacc` and `addnac`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `addacc`

```rust
/// `Rx32+=add(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_addacc_RR(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32+=add(Rs32,#s8)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_addacc_RI(rx: i32, rs: i32, const IS8: i32) -> i32;
```

## `subacc`

```rust
/// `Rx32+=sub(Rt32,Rs32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_subacc_RR(rx: i32, rt: i32, rs: i32) -> i32;
```

## `addnac`

```rust
/// `Rx32-=add(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_addnac_RR(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32-=add(Rs32,#s8)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_addnac_RI(rx: i32, rs: i32, const IS8: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5398).
