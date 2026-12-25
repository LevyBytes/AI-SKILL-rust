# Hexagon scalar: counting leading bits with `cl0`, `cl1`, `clb` and `normamt`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `cl0`

```rust
/// `Rd32=cl0(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_cl0_R(rs: i32) -> i32;

/// `Rd32=cl0(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_cl0_P(rss: i64) -> i32;
```

## `cl1`

```rust
/// `Rd32=cl1(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_cl1_R(rs: i32) -> i32;

/// `Rd32=cl1(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_cl1_P(rss: i64) -> i32;
```

## `clb`

```rust
/// `Rd32=clb(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_clb_R(rs: i32) -> i32;

/// `Rd32=clb(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_clb_P(rss: i64) -> i32;
```

## `normamt`

```rust
/// `Rd32=normamt(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_normamt_R(rs: i32) -> i32;

/// `Rd32=normamt(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_normamt_P(rss: i64) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L9639).
