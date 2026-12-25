# Hexagon scalar: packed right shift saturated to unsigned bytes with `vasrhub`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vasrhub`

```rust
/// `Rd32=vasrhub(Rss32,#u4):rnd:sat`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT0123
pub unsafe fn Q6_R_vasrhub_PI_rnd_sat(rss: i64, const IU4: u32) -> i32;

/// `Rd32=vasrhub(Rss32,#u4):sat`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vasrhub_PI_sat(rss: i64, const IU4: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11305).
