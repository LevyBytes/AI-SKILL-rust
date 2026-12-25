# Hexagon scalar: `sub` with a 64-bit result (`Q6_P_sub_PP`)

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `sub`

```rust
/// `Rdd32=sub(Rtt32,Rss32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_sub_PP(rtt: i64, rss: i64) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L2596).
