# NEON `vcombine`: joining two D registers into a Q register

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcombine`

```rust
/// Join two smaller vectors into a single larger vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcombine_f16)
// Stable since 1.94.0
#[target_feature(enable = "neon")]
pub fn vcombine_f16(a: float16x4_t, b: float16x4_t) -> float16x8_t;

/// Join two smaller vectors into a single larger vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcombine_f32)
#[target_feature(enable = "neon")]
pub fn vcombine_f32(a: float32x2_t, b: float32x2_t) -> float32x4_t;

/// Join two smaller vectors into a single larger vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcombine_s8)
#[target_feature(enable = "neon")]
pub fn vcombine_s8(a: int8x8_t, b: int8x8_t) -> int8x16_t;

/// Join two smaller vectors into a single larger vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcombine_s16)
#[target_feature(enable = "neon")]
pub fn vcombine_s16(a: int16x4_t, b: int16x4_t) -> int16x8_t;

/// Join two smaller vectors into a single larger vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcombine_s32)
#[target_feature(enable = "neon")]
pub fn vcombine_s32(a: int32x2_t, b: int32x2_t) -> int32x4_t;

/// Join two smaller vectors into a single larger vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcombine_s64)
#[target_feature(enable = "neon")]
pub fn vcombine_s64(a: int64x1_t, b: int64x1_t) -> int64x2_t;

/// Join two smaller vectors into a single larger vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcombine_u8)
#[target_feature(enable = "neon")]
pub fn vcombine_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x16_t;

/// Join two smaller vectors into a single larger vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcombine_u16)
#[target_feature(enable = "neon")]
pub fn vcombine_u16(a: uint16x4_t, b: uint16x4_t) -> uint16x8_t;
```

```rust
/// Join two smaller vectors into a single larger vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcombine_u32)
#[target_feature(enable = "neon")]
pub fn vcombine_u32(a: uint32x2_t, b: uint32x2_t) -> uint32x4_t;

/// Join two smaller vectors into a single larger vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcombine_u64)
#[target_feature(enable = "neon")]
pub fn vcombine_u64(a: uint64x1_t, b: uint64x1_t) -> uint64x2_t;

/// Join two smaller vectors into a single larger vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcombine_p8)
#[target_feature(enable = "neon")]
pub fn vcombine_p8(a: poly8x8_t, b: poly8x8_t) -> poly8x16_t;

/// Join two smaller vectors into a single larger vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcombine_p16)
#[target_feature(enable = "neon")]
pub fn vcombine_p16(a: poly16x4_t, b: poly16x4_t) -> poly16x8_t;

/// Join two smaller vectors into a single larger vector
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcombine_p64)
#[target_feature(enable = "neon")]
pub fn vcombine_p64(a: poly64x1_t, b: poly64x1_t) -> poly64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L7777).
