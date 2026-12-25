# Hexagon scalar: `f64` to integers with `convert_df2w`, `convert_df2uw`, `convert_df2d` and `convert_df2ud`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `convert_df2w`

```rust
/// `Rd32=convert_df2w(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_convert_df2w_P(rss: f64) -> i32;

/// `Rd32=convert_df2w(Rss32):chop`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_convert_df2w_P_chop(rss: f64) -> i32;
```

## `convert_df2uw`

```rust
/// `Rd32=convert_df2uw(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_convert_df2uw_P(rss: f64) -> i32;

/// `Rd32=convert_df2uw(Rss32):chop`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_convert_df2uw_P_chop(rss: f64) -> i32;
```

## `convert_df2d`

```rust
/// `Rdd32=convert_df2d(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_convert_df2d_P(rss: f64) -> i64;

/// `Rdd32=convert_df2d(Rss32):chop`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_convert_df2d_P_chop(rss: f64) -> i64;
```

## `convert_df2ud`

```rust
/// `Rdd32=convert_df2ud(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_convert_df2ud_P(rss: f64) -> i64;

/// `Rdd32=convert_df2ud(Rss32):chop`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_convert_df2ud_P_chop(rss: f64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4902).
