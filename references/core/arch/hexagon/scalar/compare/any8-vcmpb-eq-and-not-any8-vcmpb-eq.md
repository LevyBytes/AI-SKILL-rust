# Hexagon scalar: any matching byte with `any8_vcmpb_eq` and `not_any8_vcmpb_eq`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `any8_vcmpb_eq`

```rust
/// `Pd4=any8(vcmpb.eq(Rss32,Rtt32))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
pub unsafe fn Q6_p_any8_vcmpb_eq_PP(rss: i64, rtt: i64) -> i32;
```

## `not_any8_vcmpb_eq`

```rust
/// `Pd4=!any8(vcmpb.eq(Rss32,Rtt32))`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT23
/// Requires: V65
pub unsafe fn Q6_p_not_any8_vcmpb_eq_PP(rss: i64, rtt: i64) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3968).
