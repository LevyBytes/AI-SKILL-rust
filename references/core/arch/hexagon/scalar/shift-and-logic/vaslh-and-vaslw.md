# Hexagon scalar: packed arithmetic left shifts with `vaslh` and `vaslw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vaslh`

```rust
/// `Rdd32=vaslh(Rss32,#u4)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vaslh_PI(rss: i64, const IU4: u32) -> i64;

/// `Rdd32=vaslh(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vaslh_PR(rss: i64, rt: i32) -> i64;
```

## `vaslw`

```rust
/// `Rdd32=vaslw(Rss32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vaslw_PI(rss: i64, const IU5: u32) -> i64;

/// `Rdd32=vaslw(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vaslw_PR(rss: i64, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L9052).
