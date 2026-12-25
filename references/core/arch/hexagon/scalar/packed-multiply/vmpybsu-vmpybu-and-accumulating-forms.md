# Hexagon scalar: packed byte products with `vmpybsu`, `vmpybu`, `vmpybsuacc` and `vmpybuacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vmpybsu`

```rust
/// `Rdd32=vmpybsu(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpybsu_RR(rs: i32, rt: i32) -> i64;
```

## `vmpybu`

```rust
/// `Rdd32=vmpybu(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpybu_RR(rs: i32, rt: i32) -> i64;
```

## `vmpybsuacc`

```rust
/// `Rxx32+=vmpybsu(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpybsuacc_RR(rxx: i64, rs: i32, rt: i32) -> i64;
```

## `vmpybuacc`

```rust
/// `Rxx32+=vmpybu(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmpybuacc_RR(rxx: i64, rs: i32, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8803).
