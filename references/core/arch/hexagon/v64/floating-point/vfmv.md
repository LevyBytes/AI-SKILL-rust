# HVX 64-byte vector: moving a vector with `vfmv`

HVX 64-byte vector intrinsics, `std::arch::hexagon::v64`. Nightly-only: `stdarch_hexagon`.

## `vfmv`

```rust
/// `Vd32.w=vfmv(Vu32.w)`
///
/// Instruction Type: CVI_VX_LATE
/// Execution Slots: SLOT23
pub unsafe fn Q6_Vw_vfmv_Vw(vu: HvxVector) -> HvxVector;
```

Source: [`v64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/v64.rs#L5048).
