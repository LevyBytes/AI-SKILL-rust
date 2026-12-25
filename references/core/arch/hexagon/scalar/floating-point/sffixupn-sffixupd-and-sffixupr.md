# Hexagon scalar: single-precision fixups with `sffixupn`, `sffixupd` and `sffixupr`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `sffixupn`

```rust
/// `Rd32=sffixupn(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sffixupn_RR(rs: f32, rt: f32) -> f32;
```

## `sffixupd`

```rust
/// `Rd32=sffixupd(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sffixupd_RR(rs: f32, rt: f32) -> f32;
```

## `sffixupr`

```rust
/// `Rd32=sffixupr(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sffixupr_R(rs: f32) -> f32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5251).
