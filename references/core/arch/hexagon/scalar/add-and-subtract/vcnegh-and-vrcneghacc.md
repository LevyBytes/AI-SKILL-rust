# Hexagon scalar: conditional negation of halfwords with `vcnegh` and `vrcneghacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vcnegh`

```rust
/// `Rdd32=vcnegh(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vcnegh_PR(rss: i64, rt: i32) -> i64;
```

## `vrcneghacc`

```rust
/// `Rxx32+=vrcnegh(Rss32,Rt32)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vrcneghacc_PR(rxx: i64, rss: i64, rt: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10625).
