# HVX 128-byte vector: absolute values with `vabs`

HVX 128-byte vector intrinsics, `std::arch::hexagon::v128`. Nightly-only: `stdarch_hexagon`.

## `vabs`

```rust
/// `Vd32.h=vabs(Vu32.h)`
///
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vh_vabs_Vh(vu: HvxVector) -> HvxVector;

/// `Vd32.h=vabs(Vu32.h):sat`
///
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vh_vabs_Vh_sat(vu: HvxVector) -> HvxVector;

/// `Vd32.w=vabs(Vu32.w)`
///
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vw_vabs_Vw(vu: HvxVector) -> HvxVector;

/// `Vd32.w=vabs(Vu32.w):sat`
///
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vw_vabs_Vw_sat(vu: HvxVector) -> HvxVector;

/// `Vd32.b=vabs(Vu32.b)`
///
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vb_vabs_Vb(vu: HvxVector) -> HvxVector;

/// `Vd32.b=vabs(Vu32.b):sat`
///
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vb_vabs_Vb_sat(vu: HvxVector) -> HvxVector;
```

```rust
/// `Vd32.hf=vabs(Vu32.hf)`
///
/// Instruction Type: CVI_VX_LATE
/// Execution Slots: SLOT23
pub unsafe fn Q6_Vhf_vabs_Vhf(vu: HvxVector) -> HvxVector;

/// `Vd32.sf=vabs(Vu32.sf)`
///
/// Instruction Type: CVI_VX_LATE
/// Execution Slots: SLOT23
pub unsafe fn Q6_Vsf_vabs_Vsf(vu: HvxVector) -> HvxVector;

/// `Vd32.f8=vabs(Vu32.f8)`
///
/// Instruction Type: CVI_VX_LATE
/// Execution Slots: SLOT23
pub unsafe fn Q6_V_vabs_V(vu: HvxVector) -> HvxVector;
```

Source: [`v128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/v128.rs#L1147).
