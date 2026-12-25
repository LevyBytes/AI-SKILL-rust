# HVX 128-byte vector: accumulating dual products by halfwords with `vdmpyacc`, saturating (`Q6_Vw_vdmpyacc_VwVhRh_sat`, `Q6_Vw_vdmpyacc_VwVhVh_sat`)

HVX 128-byte vector intrinsics, `std::arch::hexagon::v128`. Nightly-only: `stdarch_hexagon`.

## `vdmpyacc`

```rust
/// `Vx32.w+=vdmpy(Vuu32.h,Rt32.h):sat`
///
/// Instruction Type: CVI_VX_DV
/// Execution Slots: SLOT23
pub unsafe fn Q6_Vw_vdmpyacc_VwWhRh_sat(
    vx: HvxVector,
    vuu: HvxVectorPair,
    rt: i32,
) -> HvxVector;

/// `Vx32.w+=vdmpy(Vu32.h,Rt32.h):sat`
///
/// Instruction Type: CVI_VX
/// Execution Slots: SLOT23
pub unsafe fn Q6_Vw_vdmpyacc_VwVhRh_sat(
    vx: HvxVector,
    vu: HvxVector,
    rt: i32,
) -> HvxVector;

/// `Vx32.w+=vdmpy(Vuu32.h,Rt32.uh,#1):sat`
///
/// Instruction Type: CVI_VX_DV
/// Execution Slots: SLOT23
pub unsafe fn Q6_Vw_vdmpyacc_VwWhRuh_sat(
    vx: HvxVector,
    vuu: HvxVectorPair,
    rt: i32,
) -> HvxVector;

/// `Vx32.w+=vdmpy(Vu32.h,Rt32.uh):sat`
///
/// Instruction Type: CVI_VX
/// Execution Slots: SLOT23
pub unsafe fn Q6_Vw_vdmpyacc_VwVhRuh_sat(
    vx: HvxVector,
    vu: HvxVector,
    rt: i32,
) -> HvxVector;
```

```rust
/// `Vx32.w+=vdmpy(Vu32.h,Vv32.h):sat`
///
/// Instruction Type: CVI_VX_DV
/// Execution Slots: SLOT23
pub unsafe fn Q6_Vw_vdmpyacc_VwVhVh_sat(
    vx: HvxVector,
    vu: HvxVector,
    vv: HvxVector,
) -> HvxVector;
```

Source: [`v128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/v128.rs#L1983).
