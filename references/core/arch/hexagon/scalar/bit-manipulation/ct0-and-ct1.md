# Hexagon scalar: counting trailing bits with `ct0` and `ct1`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `ct0`

```rust
/// `Rd32=ct0(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_ct0_R(rs: i32) -> i32;

/// `Rd32=ct0(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_ct0_P(rss: i64) -> i32;
```

## `ct1`

```rust
/// `Rd32=ct1(Rs32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_ct1_R(rs: i32) -> i32;

/// `Rd32=ct1(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_ct1_P(rss: i64) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L9740).
