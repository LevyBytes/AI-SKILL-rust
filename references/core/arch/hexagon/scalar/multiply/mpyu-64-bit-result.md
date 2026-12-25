# Hexagon scalar: unsigned `mpyu` with a 64-bit result (`Q6_P_mpyu_RR`, `Q6_P_mpyu_RhRl`)

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `mpyu`

```rust
/// `Rdd32=mpyu(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyu_RR(rs: i32, rt: i32) -> i64;

/// `Rdd32=mpyu(Rs32.h,Rt32.h)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyu_RhRh(rs: i32, rt: i32) -> i64;

/// `Rdd32=mpyu(Rs32.h,Rt32.h):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyu_RhRh_s1(rs: i32, rt: i32) -> i64;

/// `Rdd32=mpyu(Rs32.h,Rt32.l)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyu_RhRl(rs: i32, rt: i32) -> i64;

/// `Rdd32=mpyu(Rs32.h,Rt32.l):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyu_RhRl_s1(rs: i32, rt: i32) -> i64;

/// `Rdd32=mpyu(Rs32.l,Rt32.h)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyu_RlRh(rs: i32, rt: i32) -> i64;
```

```rust
/// `Rdd32=mpyu(Rs32.l,Rt32.h):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyu_RlRh_s1(rs: i32, rt: i32) -> i64;

/// `Rdd32=mpyu(Rs32.l,Rt32.l)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyu_RlRl(rs: i32, rt: i32) -> i64;

/// `Rdd32=mpyu(Rs32.l,Rt32.l):<<1`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_mpyu_RlRl_s1(rs: i32, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5708).
