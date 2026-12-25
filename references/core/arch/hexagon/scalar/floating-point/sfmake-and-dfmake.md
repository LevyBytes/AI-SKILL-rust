# Hexagon scalar: floating-point constants with `sfmake` and `dfmake`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `sfmake`

```rust
/// `Rd32=sfmake(#u10):neg`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sfmake_I_neg(const IU10: u32) -> f32;

/// `Rd32=sfmake(#u10):pos`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sfmake_I_pos(const IU10: u32) -> f32;
```

## `dfmake`

```rust
/// `Rdd32=dfmake(#u10):neg`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_dfmake_I_neg(const IU10: u32) -> f64;

/// `Rdd32=dfmake(#u10):pos`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_dfmake_I_pos(const IU10: u32) -> f64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5329).
