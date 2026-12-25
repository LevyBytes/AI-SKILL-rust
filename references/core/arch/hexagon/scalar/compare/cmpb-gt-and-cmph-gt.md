# Hexagon scalar: signed ordering of one byte or halfword with `cmpb_gt` and `cmph_gt`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `cmpb_gt`

```rust
/// `Pd4=cmpb.gt(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_cmpb_gt_RR(rs: i32, rt: i32) -> i32;

/// `Pd4=cmpb.gt(Rs32,#s8)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_cmpb_gt_RI(rs: i32, const IS8: i32) -> i32;
```

## `cmph_gt`

```rust
/// `Pd4=cmph.gt(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_cmph_gt_RR(rs: i32, rt: i32) -> i32;

/// `Pd4=cmph.gt(Rs32,#s8)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_cmph_gt_RI(rs: i32, const IS8: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3660).
