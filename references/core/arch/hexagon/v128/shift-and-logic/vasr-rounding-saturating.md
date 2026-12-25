# HVX 128-byte vector: narrowing right shifts with `vasr`, rounding and saturating (`Q6_Vub_vasr_VhVhR_rnd_sat`, `Q6_Vub_vasr_WuhVub_rnd_sat`)

HVX 128-byte vector intrinsics, `std::arch::hexagon::v128`. Nightly-only: `stdarch_hexagon`.

## `vasr`

```rust
/// `Vd32.b=vasr(Vu32.h,Vv32.h,Rt8):rnd:sat`
///
/// Instruction Type: CVI_VS
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vb_vasr_VhVhR_rnd_sat(vu: HvxVector, vv: HvxVector, rt: i32) -> HvxVector;

/// `Vd32.ub=vasr(Vu32.h,Vv32.h,Rt8):rnd:sat`
///
/// Instruction Type: CVI_VS
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vub_vasr_VhVhR_rnd_sat(
    vu: HvxVector,
    vv: HvxVector,
    rt: i32,
) -> HvxVector;

/// `Vd32.h=vasr(Vu32.w,Vv32.w,Rt8):rnd:sat`
///
/// Instruction Type: CVI_VS
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vh_vasr_VwVwR_rnd_sat(vu: HvxVector, vv: HvxVector, rt: i32) -> HvxVector;

/// `Vd32.uh=vasr(Vu32.uw,Vv32.uw,Rt8):rnd:sat`
///
/// Instruction Type: CVI_VS
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vuh_vasr_VuwVuwR_rnd_sat(
    vu: HvxVector,
    vv: HvxVector,
    rt: i32,
) -> HvxVector;
```

```rust
/// `Vd32.uh=vasr(Vu32.w,Vv32.w,Rt8):rnd:sat`
///
/// Instruction Type: CVI_VS
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vuh_vasr_VwVwR_rnd_sat(
    vu: HvxVector,
    vv: HvxVector,
    rt: i32,
) -> HvxVector;

/// `Vd32.ub=vasr(Vu32.uh,Vv32.uh,Rt8):rnd:sat`
///
/// Instruction Type: CVI_VS
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vub_vasr_VuhVuhR_rnd_sat(
    vu: HvxVector,
    vv: HvxVector,
    rt: i32,
) -> HvxVector;

/// `Vd32.ub=vasr(Vuu32.uh,Vv32.ub):rnd:sat`
///
/// Instruction Type: CVI_VS
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vub_vasr_WuhVub_rnd_sat(vuu: HvxVectorPair, vv: HvxVector) -> HvxVector;

/// `Vd32.uh=vasr(Vuu32.w,Vv32.uh):rnd:sat`
///
/// Instruction Type: CVI_VS
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vuh_vasr_WwVuh_rnd_sat(vuu: HvxVectorPair, vv: HvxVector) -> HvxVector;
```

Source: [`v128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/v128.rs#L1507).
