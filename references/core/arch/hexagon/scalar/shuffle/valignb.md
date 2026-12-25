# Hexagon scalar: byte alignment across two pairs with `valignb`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `valignb`

```rust
/// `Rdd32=valignb(Rtt32,Rss32,#u3)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_valignb_PPI(rtt: i64, rss: i64, const IU3: u32) -> i64;

/// `Rdd32=valignb(Rtt32,Rss32,Pu4)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_valignb_PPp(rtt: i64, rss: i64, pu: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10602).
