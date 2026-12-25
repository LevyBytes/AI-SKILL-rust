# Hexagon scalar: `f32` to integers with `convert_sf2w`, `convert_sf2uw`, `convert_sf2d` and `convert_sf2ud`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `convert_sf2w`

```rust
/// `Rd32=convert_sf2w(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_convert_sf2w_R(rs: f32) -> i32;

/// `Rd32=convert_sf2w(Rs32):chop`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_convert_sf2w_R_chop(rs: f32) -> i32;
```

## `convert_sf2uw`

```rust
/// `Rd32=convert_sf2uw(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_convert_sf2uw_R(rs: f32) -> i32;

/// `Rd32=convert_sf2uw(Rs32):chop`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_convert_sf2uw_R_chop(rs: f32) -> i32;
```

## `convert_sf2d`

```rust
/// `Rdd32=convert_sf2d(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_convert_sf2d_R(rs: f32) -> i64;

/// `Rdd32=convert_sf2d(Rs32):chop`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_convert_sf2d_R_chop(rs: f32) -> i64;
```

## `convert_sf2ud`

```rust
/// `Rdd32=convert_sf2ud(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_convert_sf2ud_R(rs: f32) -> i64;

/// `Rdd32=convert_sf2ud(Rs32):chop`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_convert_sf2ud_R_chop(rs: f32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5001).
