# HVX 64-byte vector: all-zero vectors with `vzero`

HVX 64-byte vector intrinsics, `std::arch::hexagon::v64`. Nightly-only: `stdarch_hexagon`.

## `vzero`

```rust
/// `Vd32=#0`
///
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_V_vzero() -> HvxVector;

/// `Vdd32=#0`
///
/// Instruction Type: MAPPING
/// Execution Slots: SLOT0123
pub unsafe fn Q6_W_vzero() -> HvxVectorPair;
```

Source: [`v64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/v64.rs#L1795).
