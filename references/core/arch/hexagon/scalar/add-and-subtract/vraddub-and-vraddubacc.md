# Hexagon scalar: reducing sums of unsigned bytes with `vraddub` and `vraddubacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vraddub`

```rust
/// `Rdd32=vraddub(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vraddub_PP(rss: i64, rtt: i64) -> i64;
```

## `vraddubacc`

```rust
/// `Rxx32+=vraddub(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vraddubacc_PP(rxx: i64, rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3403).
