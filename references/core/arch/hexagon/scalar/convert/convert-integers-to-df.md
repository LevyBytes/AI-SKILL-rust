# Hexagon scalar: integers to `f64` with `convert_w2df`, `convert_uw2df`, `convert_d2df` and `convert_ud2df`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `convert_w2df`

```rust
/// `Rdd32=convert_w2df(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_convert_w2df_R(rs: i32) -> f64;
```

## `convert_uw2df`

```rust
/// `Rdd32=convert_uw2df(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_convert_uw2df_R(rs: i32) -> f64;
```

## `convert_d2df`

```rust
/// `Rdd32=convert_d2df(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_convert_d2df_P(rss: i64) -> f64;
```

## `convert_ud2df`

```rust
/// `Rdd32=convert_ud2df(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_convert_ud2df_P(rss: i64) -> f64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5067).
