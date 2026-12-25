# Hexagon scalar: testing one bit with `tstbit` and `not_tstbit`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `tstbit`

```rust
/// `Pd4=tstbit(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_tstbit_RI(rs: i32, const IU5: u32) -> i32;

/// `Pd4=tstbit(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_tstbit_RR(rs: i32, rt: i32) -> i32;
```

## `not_tstbit`

```rust
/// `Pd4=!tstbit(Rs32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_not_tstbit_RI(rs: i32, const IU5: u32) -> i32;

/// `Pd4=!tstbit(Rs32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_not_tstbit_RR(rs: i32, rt: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10578).
