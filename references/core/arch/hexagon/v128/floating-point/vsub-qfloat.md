# HVX 128-byte vector: qfloat subtraction with `Q6_Vqf16_vsub_Vqf16Vqf16` and `Q6_Vqf32_vsub_Vqf32Vqf32`

HVX 128-byte vector intrinsics, `std::arch::hexagon::v128`. Nightly-only: `stdarch_hexagon`.

## `Q6_Vqf16_vsub_VhfVhf`

```rust
/// `Vd32.qf16=vsub(Vu32.hf,Vv32.hf)`
///
/// Instruction Type: CVI_VS
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vqf16_vsub_VhfVhf(vu: HvxVector, vv: HvxVector) -> HvxVector;
```

## `Q6_Vqf16_vsub_Vqf16Vqf16`

```rust
/// `Vd32.qf16=vsub(Vu32.qf16,Vv32.qf16)`
///
/// Instruction Type: CVI_VS
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vqf16_vsub_Vqf16Vqf16(vu: HvxVector, vv: HvxVector) -> HvxVector;
```

## `Q6_Vqf16_vsub_Vqf16Vhf`

```rust
/// `Vd32.qf16=vsub(Vu32.qf16,Vv32.hf)`
///
/// Instruction Type: CVI_VS
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vqf16_vsub_Vqf16Vhf(vu: HvxVector, vv: HvxVector) -> HvxVector;
```

## `Q6_Vqf32_vsub_Vqf32Vqf32`

```rust
/// `Vd32.qf32=vsub(Vu32.qf32,Vv32.qf32)`
///
/// Instruction Type: CVI_VS
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vqf32_vsub_Vqf32Vqf32(vu: HvxVector, vv: HvxVector) -> HvxVector;
```

## `Q6_Vqf32_vsub_Vqf32Vsf`

```rust
/// `Vd32.qf32=vsub(Vu32.qf32,Vv32.sf)`
///
/// Instruction Type: CVI_VS
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vqf32_vsub_Vqf32Vsf(vu: HvxVector, vv: HvxVector) -> HvxVector;
```

## `Q6_Vqf32_vsub_VsfVsf`

```rust
/// `Vd32.qf32=vsub(Vu32.sf,Vv32.sf)`
///
/// Instruction Type: CVI_VS
/// Execution Slots: SLOT0123
pub unsafe fn Q6_Vqf32_vsub_VsfVsf(vu: HvxVector, vv: HvxVector) -> HvxVector;
```

Source: [`v128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/v128.rs#L5520).
