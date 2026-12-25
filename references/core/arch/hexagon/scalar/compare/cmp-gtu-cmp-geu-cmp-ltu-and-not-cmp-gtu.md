# Hexagon scalar: unsigned ordering tests with `cmp_gtu`, `cmp_geu`, `cmp_ltu` and `not_cmp_gtu`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `cmp_gtu`

```rust
/// `Pd4=cmp.gtu(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_cmp_gtu_RR(rs: i32, rt: i32) -> i32;

/// `Pd4=cmp.gtu(Rs32,#u9)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_cmp_gtu_RI(rs: i32, const IU9: u32) -> i32;

/// `Pd4=cmp.gtu(Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_cmp_gtu_PP(rss: i64, rtt: i64) -> i32;
```

## `cmp_geu`

```rust
/// `Pd4=cmp.geu(Rs32,#u8)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_cmp_geu_RI(rs: i32, const IU8: u32) -> i32;
```

## `cmp_ltu`

```rust
/// `Pd4=cmp.ltu(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_cmp_ltu_RR(rs: i32, rt: i32) -> i32;
```

## `not_cmp_gtu`

```rust
/// `Pd4=!cmp.gtu(Rs32,Rt32)`
///
/// Instruction Type: ALU32_3op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_not_cmp_gtu_RR(rs: i32, rt: i32) -> i32;

/// `Pd4=!cmp.gtu(Rs32,#u9)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_not_cmp_gtu_RI(rs: i32, const IU9: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4381).
