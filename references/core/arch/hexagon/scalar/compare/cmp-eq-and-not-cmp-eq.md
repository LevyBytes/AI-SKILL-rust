# Hexagon scalar: equality tests with `cmp_eq` and `not_cmp_eq`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `cmp_eq`

```rust
/// `Rd32=cmp.eq(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_cmp_eq_RR(rs: i32, rt: i32) -> i32;

/// `Rd32=cmp.eq(Rs32,#s8)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_cmp_eq_RI(rs: i32, const IS8: i32) -> i32;

/// `Pd4=cmp.eq(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_cmp_eq_RR(rs: i32, rt: i32) -> i32;

/// `Pd4=cmp.eq(Rs32,#s10)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_cmp_eq_RI(rs: i32, const IS10: i32) -> i32;

/// `Pd4=cmp.eq(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_cmp_eq_PP(rss: i64, rtt: i64) -> i32;
```

## `not_cmp_eq`

```rust
/// `Rd32=!cmp.eq(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_not_cmp_eq_RR(rs: i32, rt: i32) -> i32;

/// `Rd32=!cmp.eq(Rs32,#s8)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_not_cmp_eq_RI(rs: i32, const IS8: i32) -> i32;

/// `Pd4=!cmp.eq(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_not_cmp_eq_RR(rs: i32, rt: i32) -> i32;

/// `Pd4=!cmp.eq(Rs32,#s10)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_not_cmp_eq_RI(rs: i32, const IS10: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3863).
