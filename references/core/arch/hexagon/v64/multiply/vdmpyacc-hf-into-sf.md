# HVX 64-byte vector: accumulating dual `hf` products into `sf` with `Q6_Vsf_vdmpyacc_VsfVhfVhf`

HVX 64-byte vector intrinsics, `std::arch::hexagon::v64`. Nightly-only: `stdarch_hexagon`.

## `vdmpyacc`

```rust
/// `Vx32.sf+=vdmpy(Vu32.hf,Vv32.hf)`
///
/// Instruction Type: CVI_VX
/// Execution Slots: SLOT23
pub unsafe fn Q6_Vsf_vdmpyacc_VsfVhfVhf(
    vx: HvxVector,
    vu: HvxVector,
    vv: HvxVector,
) -> HvxVector;
```

Source: [`v64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/hexagon/v64.rs#L5228).
