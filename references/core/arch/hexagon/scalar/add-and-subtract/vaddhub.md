# Hexagon scalar: packed halfword addition saturated to unsigned bytes with `vaddhub`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `vaddhub`

```rust
/// `Rd32=vaddhub(Rss32,Rtt32):sat`
///
/// Instruction Type: S_3op
/// Execution Slots: SLOT23
pub unsafe fn Q6_R_vaddhub_PP_sat(rss: i64, rtt: i64) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L4195).
