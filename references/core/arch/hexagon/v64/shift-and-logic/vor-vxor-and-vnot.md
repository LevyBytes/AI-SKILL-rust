# HVX 64-byte vector: bitwise `vor`, `vxor` and `vnot`

HVX 64-byte vector intrinsics, `std::arch::hexagon::v64`. Nightly-only: `stdarch_hexagon`.

## `vor`

```rust
/// `Vd32=vor(Vu32,Vv32)`
///
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_V_vor_VV(vu: HvxVector, vv: HvxVector) -> HvxVector;
```

## `vxor`

```rust
/// `Vd32=vxor(Vu32,Vv32)`
///
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_V_vxor_VV(vu: HvxVector, vv: HvxVector) -> HvxVector;
```

## `vnot`

```rust
/// `Vd32=vnot(Vu32)`
///
/// Instruction Type: CVI_VA
/// Execution Slots: SLOT0123
pub unsafe fn Q6_V_vnot_V(vu: HvxVector) -> HvxVector;
```

Source: [`v64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/v64.rs#L3045).
