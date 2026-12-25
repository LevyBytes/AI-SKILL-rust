# Hexagon scalar: dual byte products with `vdmpybsu` and `vdmpybsuacc`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vdmpybsu`

```rust
/// `Rdd32=vdmpybsu(Rss32,Rtt32):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vdmpybsu_PP_sat(rss: i64, rtt: i64) -> i64;
```

## `vdmpybsuacc`

```rust
/// `Rxx32+=vdmpybsu(Rss32,Rtt32):sat`
///
/// Instruction Type: M
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vdmpybsuacc_PP_sat(rxx: i64, rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L8770).
