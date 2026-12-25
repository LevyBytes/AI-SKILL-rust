# Hexagon scalar: complex multiply with `cmpy`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `cmpy`

```rust
/// `Rd32=cmpy(Rs32,Rt32):rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_cmpy_RR_rnd_sat(rs: i32, rt: i32) -> i32;

/// `Rd32=cmpy(Rs32,Rt32):<<1:rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_cmpy_RR_s1_rnd_sat(rs: i32, rt: i32) -> i32;

/// `Rd32=cmpy(Rs32,Rt32*):rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_cmpy_RR_conj_rnd_sat(rs: i32, rt: i32) -> i32;

/// `Rd32=cmpy(Rs32,Rt32*):<<1:rnd:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_cmpy_RR_conj_s1_rnd_sat(rs: i32, rt: i32) -> i32;

/// `Rdd32=cmpy(Rs32,Rt32):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_cmpy_RR_sat(rs: i32, rt: i32) -> i64;

/// `Rdd32=cmpy(Rs32,Rt32):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_cmpy_RR_s1_sat(rs: i32, rt: i32) -> i64;
```

```rust
/// `Rdd32=cmpy(Rs32,Rt32*):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_cmpy_RR_conj_sat(rs: i32, rt: i32) -> i64;

/// `Rdd32=cmpy(Rs32,Rt32*):<<1:sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_cmpy_RR_conj_s1_sat(rs: i32, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5510).
