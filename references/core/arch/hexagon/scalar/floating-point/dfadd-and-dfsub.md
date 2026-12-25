# Hexagon scalar: double-precision `dfadd` and `dfsub`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `dfadd`

```rust
/// `Rdd32=dfadd(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
/// Requires: V66
pub unsafe fn Q6_P_dfadd_PP(rss: f64, rtt: f64) -> f64;
```

## `dfsub`

```rust
/// `Rdd32=dfsub(Rss32,Rtt32)`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
/// Requires: V66
pub unsafe fn Q6_P_dfsub_PP(rss: f64, rtt: f64) -> f64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11690).
