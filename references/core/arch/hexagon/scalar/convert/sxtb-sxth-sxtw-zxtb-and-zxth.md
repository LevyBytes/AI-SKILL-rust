# Hexagon scalar: sign and zero extension with `sxtb`, `sxth`, `sxtw`, `zxtb` and `zxth`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `sxtb`

```rust
/// `Rd32=sxtb(Rs32)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_sxtb_R(rs: i32) -> i32;
```

## `sxth`

```rust
/// `Rd32=sxth(Rs32)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_sxth_R(rs: i32) -> i32;
```

## `sxtw`

```rust
/// `Rdd32=sxtw(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_sxtw_R(rs: i32) -> i64;
```

## `zxtb`

```rust
/// `Rd32=zxtb(Rs32)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_zxtb_R(rs: i32) -> i32;
```

## `zxth`

```rust
/// `Rd32=zxth(Rs32)`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_zxth_R(rs: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2741).
