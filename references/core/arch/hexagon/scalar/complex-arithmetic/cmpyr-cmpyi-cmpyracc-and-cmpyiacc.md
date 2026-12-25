# Hexagon scalar: real or imaginary part of a complex product with `cmpyr`, `cmpyi`, `cmpyracc` and `cmpyiacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `cmpyr`

```rust
/// `Rdd32=cmpyr(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_cmpyr_RR(rs: i32, rt: i32) -> i64;
```

## `cmpyi`

```rust
/// `Rdd32=cmpyi(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_cmpyi_RR(rs: i32, rt: i32) -> i64;
```

## `cmpyracc`

```rust
/// `Rxx32+=cmpyr(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_cmpyracc_RR(rxx: i64, rs: i32, rt: i32) -> i64;
```

## `cmpyiacc`

```rust
/// `Rxx32+=cmpyi(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_cmpyiacc_RR(rxx: i64, rs: i32, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5499).
