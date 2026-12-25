# Hexagon scalar: changing one bit with `setbit`, `clrbit` and `togglebit`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `setbit`

```rust
/// `Rd32=setbit(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_setbit_RI(rs: i32, const IU5: u32) -> i32;

/// `Rd32=setbit(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_setbit_RR(rs: i32, rt: i32) -> i32;
```

## `clrbit`

```rust
/// `Rd32=clrbit(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_clrbit_RI(rs: i32, const IU5: u32) -> i32;

/// `Rd32=clrbit(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_clrbit_RR(rs: i32, rt: i32) -> i32;
```

## `togglebit`

```rust
/// `Rd32=togglebit(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_togglebit_RI(rs: i32, const IU5: u32) -> i32;

/// `Rd32=togglebit(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_togglebit_RR(rs: i32, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10408).
