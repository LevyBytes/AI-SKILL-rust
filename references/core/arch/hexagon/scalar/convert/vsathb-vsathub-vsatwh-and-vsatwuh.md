# Hexagon scalar: packed saturation with `vsathb`, `vsathub`, `vsatwh` and `vsatwuh`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vsathb`

```rust
/// `Rd32=vsathb(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vsathb_R(rs: i32) -> i32;

/// `Rd32=vsathb(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vsathb_P(rss: i64) -> i32;

/// `Rdd32=vsathb(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vsathb_P(rss: i64) -> i64;
```

## `vsathub`

```rust
/// `Rd32=vsathub(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vsathub_R(rs: i32) -> i32;

/// `Rd32=vsathub(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vsathub_P(rss: i64) -> i32;

/// `Rdd32=vsathub(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vsathub_P(rss: i64) -> i64;
```

## `vsatwh`

```rust
/// `Rd32=vsatwh(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vsatwh_P(rss: i64) -> i32;

/// `Rdd32=vsatwh(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vsatwh_P(rss: i64) -> i64;
```

## `vsatwuh`

```rust
/// `Rd32=vsatwuh(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vsatwuh_P(rss: i64) -> i32;

/// `Rdd32=vsatwuh(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vsatwuh_P(rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10475).
