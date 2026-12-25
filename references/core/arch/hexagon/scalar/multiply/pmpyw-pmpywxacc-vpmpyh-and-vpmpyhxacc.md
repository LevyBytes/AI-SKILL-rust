# Hexagon scalar: polynomial products with `pmpyw`, `pmpywxacc`, `vpmpyh` and `vpmpyhxacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `pmpyw`

```rust
/// `Rdd32=pmpyw(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_pmpyw_RR(rs: i32, rt: i32) -> i64;
```

## `pmpywxacc`

```rust
/// `Rxx32^=pmpyw(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_pmpywxacc_RR(rxx: i64, rs: i32, rt: i32) -> i64;
```

## `vpmpyh`

```rust
/// `Rdd32=vpmpyh(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vpmpyh_RR(rs: i32, rt: i32) -> i64;
```

## `vpmpyhxacc`

```rust
/// `Rxx32^=vpmpyh(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vpmpyhxacc_RR(rxx: i64, rs: i32, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8583).
