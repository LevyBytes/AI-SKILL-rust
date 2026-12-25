# HVX 128-byte vector: subtracting lanes under a mask with `condnac`

HVX 128-byte vector intrinsics, `std::arch::hexagon::v128`. Nightly-only: `stdarch_hexagon`.

## `condnac`

```rust
/// `if (!Qv4) Vx32.b-=Vu32.b`
///
/// This is a compound operation composed of multiple HVX instructions.
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vb_condnac_QnVbVb(
    qv: HvxVectorPred,
    vx: HvxVector,
    vu: HvxVector,
) -> HvxVector;

/// `if (Qv4) Vx32.b-=Vu32.b`
///
/// This is a compound operation composed of multiple HVX instructions.
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vb_condnac_QVbVb(
    qv: HvxVectorPred,
    vx: HvxVector,
    vu: HvxVector,
) -> HvxVector;

/// `if (!Qv4) Vx32.h-=Vu32.h`
///
/// This is a compound operation composed of multiple HVX instructions.
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vh_condnac_QnVhVh(
    qv: HvxVectorPred,
    vx: HvxVector,
    vu: HvxVector,
) -> HvxVector;
```

```rust
/// `if (Qv4) Vx32.h-=Vu32.h`
///
/// This is a compound operation composed of multiple HVX instructions.
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vh_condnac_QVhVh(
    qv: HvxVectorPred,
    vx: HvxVector,
    vu: HvxVector,
) -> HvxVector;

/// `if (!Qv4) Vx32.w-=Vu32.w`
///
/// This is a compound operation composed of multiple HVX instructions.
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vw_condnac_QnVwVw(
    qv: HvxVectorPred,
    vx: HvxVector,
    vu: HvxVector,
) -> HvxVector;

/// `if (Qv4) Vx32.w-=Vu32.w`
///
/// This is a compound operation composed of multiple HVX instructions.
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vw_condnac_QVwVw(
    qv: HvxVectorPred,
    vx: HvxVector,
    vu: HvxVector,
) -> HvxVector;
```

Source: [`v128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/v128.rs#L6921).
