# Hexagon scalar: integer products in one register with `mpyi`, `mpyui`, `mpyiacc` and `mpyinac`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `mpyi`

```rust
/// `Rd32=mpyi(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpyi_RR(rs: i32, rt: i32) -> i32;

/// `Rd32=mpyi(Rs32,#m9)`
///
/// Instruction Type: M
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_mpyi_RI(rs: i32, im9: i32) -> i32;
```

## `mpyui`

```rust
/// `Rd32=mpyui(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_mpyui_RR(rs: i32, rt: i32) -> i32;
```

## `mpyiacc`

```rust
/// `Rx32+=mpyi(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpyiacc_RR(rx: i32, rs: i32, rt: i32) -> i32;

/// `Rx32+=mpyi(Rs32,#u8)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpyiacc_RI(rx: i32, rs: i32, const IU8: u32) -> i32;
```

## `mpyinac`

```rust
/// `Rx32-=mpyi(Rs32,#u8)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_mpyinac_RI(rx: i32, rs: i32, const IU8: u32) -> i32;

/// `Rx32-=mpyi(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
/// Requires: V66
pub unsafe fn Q6_R_mpyinac_RR(rx: i32, rs: i32, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L7241).
