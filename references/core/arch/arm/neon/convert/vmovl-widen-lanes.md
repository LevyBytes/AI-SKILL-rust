# NEON `vmovl`: widening integer lanes

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmovl`

```rust
/// Vector long move.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovl_s16)
#[target_feature(enable = "neon")]
pub fn vmovl_s16(a: int16x4_t) -> int32x4_t;

/// Vector long move.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovl_s32)
#[target_feature(enable = "neon")]
pub fn vmovl_s32(a: int32x2_t) -> int64x2_t;

/// Vector long move.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovl_s8)
#[target_feature(enable = "neon")]
pub fn vmovl_s8(a: int8x8_t) -> int16x8_t;

/// Vector long move.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovl_u16)
#[target_feature(enable = "neon")]
pub fn vmovl_u16(a: uint16x4_t) -> uint32x4_t;

/// Vector long move.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovl_u32)
#[target_feature(enable = "neon")]
pub fn vmovl_u32(a: uint32x2_t) -> uint64x2_t;

/// Vector long move.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmovl_u8)
#[target_feature(enable = "neon")]
pub fn vmovl_u8(a: uint8x8_t) -> uint16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L32044).
