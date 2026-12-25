# Hexagon scalar: packed arithmetic right shifts with `vasrh` and `vasrw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vasrh`

```rust
/// `Rdd32=vasrh(Rss32,#u4)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vasrh_PI(rss: i64, const IU4: u32) -> i64;

/// `Rdd32=vasrh(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vasrh_PR(rss: i64, rt: i32) -> i64;

/// `Rdd32=vasrh(Rss32,#u4):rnd`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_P_vasrh_PI_rnd(rss: i64, const IU4: u32) -> i64;
```

## `vasrw`

```rust
/// `Rd32=vasrw(Rss32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vasrw_PI(rss: i64, const IU5: u32) -> i32;

/// `Rdd32=vasrw(Rss32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vasrw_PI(rss: i64, const IU5: u32) -> i64;

/// `Rd32=vasrw(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vasrw_PR(rss: i64, rt: i32) -> i32;

/// `Rdd32=vasrw(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vasrw_PR(rss: i64, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L9427).
