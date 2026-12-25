# Hexagon scalar: signed ordering tests with `cmp_gt`, `cmp_ge`, `cmp_lt` and `not_cmp_gt`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `cmp_gt`

```rust
/// `Pd4=cmp.gt(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_cmp_gt_RR(rs: i32, rt: i32) -> i32;

/// `Pd4=cmp.gt(Rs32,#s10)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_cmp_gt_RI(rs: i32, const IS10: i32) -> i32;

/// `Pd4=cmp.gt(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_cmp_gt_PP(rss: i64, rtt: i64) -> i32;
```

## `cmp_ge`

```rust
/// `Pd4=cmp.ge(Rs32,#s8)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_cmp_ge_RI(rs: i32, const IS8: i32) -> i32;
```

## `cmp_lt`

```rust
/// `Pd4=cmp.lt(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_cmp_lt_RR(rs: i32, rt: i32) -> i32;
```

## `not_cmp_gt`

```rust
/// `Pd4=!cmp.gt(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_not_cmp_gt_RR(rs: i32, rt: i32) -> i32;

/// `Pd4=!cmp.gt(Rs32,#s10)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_not_cmp_gt_RI(rs: i32, const IS10: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4346).
