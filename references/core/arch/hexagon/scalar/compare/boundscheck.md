# Hexagon scalar: testing a value against bounds with `boundscheck`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `boundscheck`

```rust
/// `Pd4=boundscheck(Rs32,Rtt32)`
///
/// Instruction Type: ALU64
/// Execution Slots: SLOT0123
pub unsafe fn Q6_p_boundscheck_RP(rs: i32, rtt: i64) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L3625).
