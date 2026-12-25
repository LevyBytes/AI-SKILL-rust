# Hexagon scalar: single-precision `sfadd` and `sfsub`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `sfadd`

```rust
/// `Rd32=sfadd(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sfadd_RR(rs: f32, rt: f32) -> f32;
```

## `sfsub`

```rust
/// `Rd32=sfsub(Rs32,Rt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sfsub_RR(rs: f32, rt: f32) -> f32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5172).
