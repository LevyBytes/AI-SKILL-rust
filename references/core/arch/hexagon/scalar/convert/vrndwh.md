# Hexagon scalar: rounding packed words to halfwords with `vrndwh`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vrndwh`

```rust
/// `Rd32=vrndwh(Rss32)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vrndwh_P(rss: i64) -> i32;

/// `Rd32=vrndwh(Rss32):sat`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vrndwh_P_sat(rss: i64) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L10658).
