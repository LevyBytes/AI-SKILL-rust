# Hexagon scalar: packed logical right shifts with `vlsrh` and `vlsrw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vlsrh`

```rust
/// `Rdd32=vlsrh(Rss32,#u4)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vlsrh_PI(rss: i64, const IU4: u32) -> i64;

/// `Rdd32=vlsrh(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vlsrh_PR(rss: i64, rt: i32) -> i64;
```

## `vlsrw`

```rust
/// `Rdd32=vlsrw(Rss32,#u5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vlsrw_PI(rss: i64, const IU5: u32) -> i64;

/// `Rdd32=vlsrw(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vlsrw_PR(rss: i64, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10217).
