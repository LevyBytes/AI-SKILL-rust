# Hexagon scalar: splicing bytes of two pairs with `vspliceb`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vspliceb`

```rust
/// `Rdd32=vspliceb(Rss32,Rtt32,#u3)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vspliceb_PPI(rss: i64, rtt: i64, const IU3: u32) -> i64;

/// `Rdd32=vspliceb(Rss32,Rtt32,Pu4)`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_P_vspliceb_PPp(rss: i64, rtt: i64, pu: i32) -> i64;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10791).
