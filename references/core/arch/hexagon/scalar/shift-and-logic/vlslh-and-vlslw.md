# Hexagon scalar: packed logical left shifts with `vlslh` and `vlslw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vlslh`

```rust
/// `Rdd32=vlslh(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vlslh_PR(rss: i64, rt: i32) -> i64;
```

## `vlslw`

```rust
/// `Rdd32=vlslw(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vlslw_PR(rss: i64, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10038).
