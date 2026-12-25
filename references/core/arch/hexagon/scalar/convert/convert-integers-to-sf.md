# Hexagon scalar: integers to `f32` with `convert_w2sf`, `convert_uw2sf`, `convert_d2sf` and `convert_ud2sf`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `convert_w2sf`

```rust
/// `Rd32=convert_w2sf(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_convert_w2sf_R(rs: i32) -> f32;
```

## `convert_uw2sf`

```rust
/// `Rd32=convert_uw2sf(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_convert_uw2sf_R(rs: i32) -> f32;
```

## `convert_d2sf`

```rust
/// `Rd32=convert_d2sf(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_convert_d2sf_P(rss: i64) -> f32;
```

## `convert_ud2sf`

```rust
/// `Rd32=convert_ud2sf(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_convert_ud2sf_P(rss: i64) -> f32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L5078).
