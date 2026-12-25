# Hexagon scalar: single-precision multiply, multiply-add and multiply-subtract with `sfmpy`, `sfmpyacc` and `sfmpynac`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `sfmpy`

```rust
/// `Rd32=sfmpy(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sfmpy_RR(rs: f32, rt: f32) -> f32;
```

## `sfmpyacc`

```rust
/// `Rx32+=sfmpy(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sfmpyacc_RR(rx: f32, rs: f32, rt: f32) -> f32;

/// `Rx32+=sfmpy(Rs32,Rt32):lib`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sfmpyacc_RR_lib(rx: f32, rs: f32, rt: f32) -> f32;

/// `Rx32+=sfmpy(Rs32,Rt32,Pu4):scale`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sfmpyacc_RRp_scale(rx: f32, rs: f32, rt: f32, pu: i32) -> f32;
```

## `sfmpynac`

```rust
/// `Rx32-=sfmpy(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sfmpynac_RR(rx: f32, rs: f32, rt: f32) -> f32;

/// `Rx32-=sfmpy(Rs32,Rt32):lib`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sfmpynac_RR_lib(rx: f32, rs: f32, rt: f32) -> f32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5376).
