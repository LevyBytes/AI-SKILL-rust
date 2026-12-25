# Hexagon scalar: dual word products with `vdmpyw` and `vdmpywacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vdmpyw`

```rust
/// `Rdd32=vdmpyw(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT3
/// Requires: V67, Audio
pub unsafe fn Q6_P_vdmpyw_PP(rss: i64, rtt: i64) -> i64;
```

## `vdmpywacc`

```rust
/// `Rxx32+=vdmpyw(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT3
/// Requires: V67, Audio
pub unsafe fn Q6_P_vdmpywacc_PP(rxx: i64, rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11985).
