# Hexagon scalar: copying registers and loading immediates with `Q6_R_equals_R`, `Q6_R_equals_I` and `Q6_Rh_equals_I`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `equals`

```rust
/// `Rd32=Rs32`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_equals_R(rs: i32) -> i32;

/// `Rx32.h=#u16`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Rh_equals_I(rx: i32, const IU16: u32) -> i32;

/// `Rx32.l=#u16`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Rl_equals_I(rx: i32, const IU16: u32) -> i32;

/// `Rdd32=Rss32`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_P_equals_P(rss: i64) -> i64;

/// `Rdd32=#s8`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT0123
pub unsafe fn Q6_P_equals_I(const IS8: i32) -> i64;

/// `Rd32=#s16`
///
/// Instruction Type: ALU32_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_equals_I(const IS16: i32) -> i32;
```

```rust
/// `Pd4=Rs32`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_equals_R(rs: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2773).
