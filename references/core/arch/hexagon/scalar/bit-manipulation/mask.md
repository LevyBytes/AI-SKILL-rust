# Hexagon scalar: building a bit mask with `mask`

Hexagon scalar intrinsics, `std::arch::hexagon::scalar`. Nightly-only: `stdarch_hexagon`.

## `mask`

```rust
/// `Rd32=mask(#u5,#U5)`
///
/// Instruction Type: S_2op
/// Execution Slots: SLOT23
/// Requires: V66
pub unsafe fn Q6_R_mask_II(const IU5: u32, const IU5_2: u32) -> i32;
```

Source: [`scalar.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/scalar.rs#L11730).
