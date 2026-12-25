# Hexagon scalar: single-precision comparisons with `sfcmp_eq`, `sfcmp_gt`, `sfcmp_ge` and `sfcmp_uo`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `sfcmp_eq`

```rust
/// `Pd4=sfcmp.eq(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_sfcmp_eq_RR(rs: f32, rt: f32) -> i32;
```

## `sfcmp_gt`

```rust
/// `Pd4=sfcmp.gt(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_sfcmp_gt_RR(rs: f32, rt: f32) -> i32;
```

## `sfcmp_ge`

```rust
/// `Pd4=sfcmp.ge(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_sfcmp_ge_RR(rs: f32, rt: f32) -> i32;
```

## `sfcmp_uo`

```rust
/// `Pd4=sfcmp.uo(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_sfcmp_uo_RR(rs: f32, rt: f32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5196).
