# Hexagon scalar: zeroing a data cache address with `Q6_dczeroa_A`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `Q6_dczeroa_A`

```rust
/// `dczeroa(Rs32)`
///
/// Instruction Type: ST
/// Execution Slots: SLOT0
pub unsafe fn Q6_dczeroa_A(rs: i32);
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11398).
