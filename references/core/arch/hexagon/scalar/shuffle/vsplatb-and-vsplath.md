# Hexagon scalar: broadcasting with `vsplatb` and `vsplath`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vsplatb`

```rust
/// `Rd32=vsplatb(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vsplatb_R(rs: i32) -> i32;

/// `Rdd32=vsplatb(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
/// Requires: V62
pub unsafe fn Q6_P_vsplatb_R(rs: i32) -> i64;
```

## `vsplath`

```rust
/// `Rdd32=vsplath(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vsplath_R(rs: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10768).
