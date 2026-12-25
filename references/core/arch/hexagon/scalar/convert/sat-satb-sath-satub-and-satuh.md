# Hexagon scalar: saturating a register with `sat`, `satb`, `sath`, `satub` and `satuh`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `sat`

```rust
/// `Rd32=sat(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sat_P(rss: i64) -> i32;
```

## `satb`

```rust
/// `Rd32=satb(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_satb_R(rs: i32) -> i32;
```

## `sath`

```rust
/// `Rd32=sath(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_sath_R(rs: i32) -> i32;
```

## `satub`

```rust
/// `Rd32=satub(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_satub_R(rs: i32) -> i32;
```

## `satuh`

```rust
/// `Rd32=satuh(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_satuh_R(rs: i32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2398).
