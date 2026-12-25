# Hexagon scalar: choosing lanes by predicate with `Q6_P_vmux_pPP`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `Q6_P_vmux_pPP`

```rust
/// `Rdd32=vmux(Pu4,Rss32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vmux_pPP(pu: i32, rss: i64, rtt: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4574).
