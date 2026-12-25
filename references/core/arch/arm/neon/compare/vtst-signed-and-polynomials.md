# NEON `vtst` and `vtstq` for signed integers and polynomials: testing bits

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vtst`

```rust
/// Signed compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtst_s8)
#[target_feature(enable = "neon")]
pub fn vtst_s8(a: int8x8_t, b: int8x8_t) -> uint8x8_t;

/// Signed compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtstq_s8)
#[target_feature(enable = "neon")]
pub fn vtstq_s8(a: int8x16_t, b: int8x16_t) -> uint8x16_t;

/// Signed compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtst_s16)
#[target_feature(enable = "neon")]
pub fn vtst_s16(a: int16x4_t, b: int16x4_t) -> uint16x4_t;

/// Signed compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtstq_s16)
#[target_feature(enable = "neon")]
pub fn vtstq_s16(a: int16x8_t, b: int16x8_t) -> uint16x8_t;

/// Signed compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtst_s32)
#[target_feature(enable = "neon")]
pub fn vtst_s32(a: int32x2_t, b: int32x2_t) -> uint32x2_t;

/// Signed compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtstq_s32)
#[target_feature(enable = "neon")]
pub fn vtstq_s32(a: int32x4_t, b: int32x4_t) -> uint32x4_t;

/// Signed compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtst_p8)
#[target_feature(enable = "neon")]
pub fn vtst_p8(a: poly8x8_t, b: poly8x8_t) -> uint8x8_t;

/// Signed compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtstq_p8)
#[target_feature(enable = "neon")]
pub fn vtstq_p8(a: poly8x16_t, b: poly8x16_t) -> uint8x16_t;
```

```rust
/// Signed compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtst_p16)
#[target_feature(enable = "neon")]
pub fn vtst_p16(a: poly16x4_t, b: poly16x4_t) -> uint16x4_t;

/// Signed compare bitwise Test bits nonzero
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtstq_p16)
#[target_feature(enable = "neon")]
pub fn vtstq_p16(a: poly16x8_t, b: poly16x8_t) -> uint16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L67898).
