# HVX 128-byte vector: integer `vsub` on vector pairs, saturating (`Q6_Wh_vsub_WhWh_sat`, `Q6_Wub_vsub_WubWub_sat`)

HVX 128-byte vector intrinsics, `std::arch::hexagon::v128`. Nightly-only: `stdarch_hexagon`.

## `vsub`

```rust
/// `Vdd32.h=vsub(Vuu32.h,Vvv32.h):sat`
///
/// Instruction Type: CVI_VA_DV
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Wh_vsub_WhWh_sat(vuu: HvxVectorPair, vvv: HvxVectorPair) -> HvxVectorPair;

/// `Vdd32.ub=vsub(Vuu32.ub,Vvv32.ub):sat`
///
/// Instruction Type: CVI_VA_DV
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Wub_vsub_WubWub_sat(
    vuu: HvxVectorPair,
    vvv: HvxVectorPair,
) -> HvxVectorPair;

/// `Vdd32.uh=vsub(Vuu32.uh,Vvv32.uh):sat`
///
/// Instruction Type: CVI_VA_DV
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Wuh_vsub_WuhWuh_sat(
    vuu: HvxVectorPair,
    vvv: HvxVectorPair,
) -> HvxVectorPair;

/// `Vdd32.w=vsub(Vuu32.w,Vvv32.w):sat`
///
/// Instruction Type: CVI_VA_DV
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Ww_vsub_WwWw_sat(vuu: HvxVectorPair, vvv: HvxVectorPair) -> HvxVectorPair;

/// `Vdd32.b=vsub(Vuu32.b,Vvv32.b):sat`
///
/// Instruction Type: CVI_VA_DV
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Wb_vsub_WbWb_sat(vuu: HvxVectorPair, vvv: HvxVectorPair) -> HvxVectorPair;
```

```rust
/// `Vdd32.uw=vsub(Vuu32.uw,Vvv32.uw):sat`
///
/// Instruction Type: CVI_VA_DV
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Wuw_vsub_WuwWuw_sat(
    vuu: HvxVectorPair,
    vvv: HvxVectorPair,
) -> HvxVectorPair;
```

Source: [`v128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/v128.rs#L3660).
