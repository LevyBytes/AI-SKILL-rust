# Hexagon scalar: between `f32` and `f64` with `convert_sf2df` and `convert_df2sf`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `convert_sf2df`

```rust
/// `Rdd32=convert_sf2df(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_convert_sf2df_R(rs: f32) -> f64;
```

## `convert_df2sf`

```rust
/// `Rd32=convert_df2sf(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_convert_df2sf_P(rss: f64) -> f32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4946).
