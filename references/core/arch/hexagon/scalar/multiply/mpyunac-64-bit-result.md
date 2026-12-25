# Hexagon scalar: unsigned `mpyunac` from 64 bits (`Q6_P_mpyunac_RR`, `Q6_P_mpyunac_RhRl`)

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `mpyunac`

```rust
/// `Rxx32-=mpyu(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyunac_RR(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32-=mpyu(Rs32.h,Rt32.h)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyunac_RhRh(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32-=mpyu(Rs32.h,Rt32.h):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyunac_RhRh_s1(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32-=mpyu(Rs32.h,Rt32.l)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyunac_RhRl(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32-=mpyu(Rs32.h,Rt32.l):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyunac_RhRl_s1(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32-=mpyu(Rs32.l,Rt32.h)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyunac_RlRh(rxx: i64, rs: i32, rt: i32) -> i64;
```

```rust
/// `Rxx32-=mpyu(Rs32.l,Rt32.h):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyunac_RlRh_s1(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32-=mpyu(Rs32.l,Rt32.l)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyunac_RlRl(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32-=mpyu(Rs32.l,Rt32.l):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyunac_RlRl_s1(rxx: i64, rs: i32, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5697).
