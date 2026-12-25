# Hexagon scalar: `mpyacc` into 64 bits (`Q6_P_mpyacc_RR`, `Q6_P_mpyacc_RhRl`)

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `mpyacc`

```rust
/// `Rxx32+=mpy(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyacc_RR(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32+=mpy(Rs32.h,Rt32.h)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyacc_RhRh(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32+=mpy(Rs32.h,Rt32.h):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyacc_RhRh_s1(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32+=mpy(Rs32.h,Rt32.l)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyacc_RhRl(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32+=mpy(Rs32.h,Rt32.l):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyacc_RhRl_s1(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32+=mpy(Rs32.l,Rt32.h)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyacc_RlRh(rxx: i64, rs: i32, rt: i32) -> i64;
```

```rust
/// `Rxx32+=mpy(Rs32.l,Rt32.h):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyacc_RlRh_s1(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32+=mpy(Rs32.l,Rt32.l)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyacc_RlRl(rxx: i64, rs: i32, rt: i32) -> i64;

/// `Rxx32+=mpy(Rs32.l,Rt32.l):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyacc_RlRl_s1(rxx: i64, rs: i32, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5642).
