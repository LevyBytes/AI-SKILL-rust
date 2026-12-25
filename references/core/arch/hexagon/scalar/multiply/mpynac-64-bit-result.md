# Hexagon scalar: `mpynac` from 64 bits (`Q6_P_mpynac_RR`, `Q6_P_mpynac_RhRl`)

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `mpynac`

```rust
/// `Rxx32-=mpy(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpynac_RR(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32-=mpy(Rs32.h,Rt32.h)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpynac_RhRh(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32-=mpy(Rs32.h,Rt32.h):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpynac_RhRh_s1(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32-=mpy(Rs32.h,Rt32.l)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpynac_RhRl(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32-=mpy(Rs32.h,Rt32.l):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpynac_RhRl_s1(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32-=mpy(Rs32.l,Rt32.h)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpynac_RlRh(rxx: i64, rs: i32, rt: i32) -> i64;
```

```rust
/// `Rxx32-=mpy(Rs32.l,Rt32.h):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpynac_RlRh_s1(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32-=mpy(Rs32.l,Rt32.l)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpynac_RlRl(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32-=mpy(Rs32.l,Rt32.l):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpynac_RlRl_s1(rxx: i64, rs: i32, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5653).
