# HVX 64-byte vector: broadcasting a scalar with `vsplat`

HVX 64-byte vector intrinsics, `std::arch::hexagon::v64`. Nightly-only: `stdarch_hexagon`.

## `vsplat`

```rust
/// `Vd32=vsplat(Rt32)`
///
/// Instruction Type: CVI_VX_LATE
/// Execution Slots: SLOT23
pub unsafe fn Q6_V_vsplat_R(rt: i32) -> HvxVector;

/// `Vd32.b=vsplat(Rt32)`
///
/// Instruction Type: CVI_VX_LATE
/// Execution Slots: SLOT23
pub unsafe fn Q6_Vb_vsplat_R(rt: i32) -> HvxVector;

/// `Vd32.h=vsplat(Rt32)`
///
/// Instruction Type: CVI_VX_LATE
/// Execution Slots: SLOT23
pub unsafe fn Q6_Vh_vsplat_R(rt: i32) -> HvxVector;
```

Source: [`v64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/v64.rs#L1087).
