# Hexagon scalar: complex rotation with `vcrotate`, `vrcrotate` and `vrcrotateacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vcrotate`

```rust
/// `Rdd32=vcrotate(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vcrotate_PR(rss: i64, rt: i32) -> i64;
```

## `vrcrotate`

```rust
/// `Rdd32=vrcrotate(Rss32,Rt32,#u2)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrcrotate_PRI(rss: i64, rt: i32, const IU2: u32) -> i64;
```

## `vrcrotateacc`

```rust
/// `Rxx32+=vrcrotate(Rss32,Rt32,#u2)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrcrotateacc_PRI(rxx: i64, rss: i64, rt: i32, const IU2: u32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10636).
