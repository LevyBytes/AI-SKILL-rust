# Hexagon scalar: reducing maximum with `vrmaxh`, `vrmaxuh`, `vrmaxw` and `vrmaxuw`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vrmaxh`

```rust
/// `Rxx32=vrmaxh(Rss32,Ru32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmaxh_PR(rxx: i64, rss: i64, ru: i32) -> i64;
```

## `vrmaxuh`

```rust
/// `Rxx32=vrmaxuh(Rss32,Ru32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmaxuh_PR(rxx: i64, rss: i64, ru: i32) -> i64;
```

## `vrmaxw`

```rust
/// `Rxx32=vrmaxw(Rss32,Ru32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmaxw_PR(rxx: i64, rss: i64, ru: i32) -> i64;
```

## `vrmaxuw`

```rust
/// `Rxx32=vrmaxuw(Rss32,Ru32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrmaxuw_PR(rxx: i64, rss: i64, ru: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4107).
