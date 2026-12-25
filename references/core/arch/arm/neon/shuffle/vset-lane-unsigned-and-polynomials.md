# NEON `vset_lane` and `vsetq_lane` for unsigned integers and polynomials: replacing one lane

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vset`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vset_lane_u8)
#[target_feature(enable = "neon")]
pub fn vset_lane_u8(a: u8, b: uint8x8_t, const LANE: i32) -> uint8x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsetq_lane_u8)
#[target_feature(enable = "neon")]
pub fn vsetq_lane_u8(a: u8, b: uint8x16_t, const LANE: i32) -> uint8x16_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vset_lane_u16)
#[target_feature(enable = "neon")]
pub fn vset_lane_u16(a: u16, b: uint16x4_t, const LANE: i32) -> uint16x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsetq_lane_u16)
#[target_feature(enable = "neon")]
pub fn vsetq_lane_u16(a: u16, b: uint16x8_t, const LANE: i32) -> uint16x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vset_lane_u32)
#[target_feature(enable = "neon")]
pub fn vset_lane_u32(a: u32, b: uint32x2_t, const LANE: i32) -> uint32x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsetq_lane_u32)
#[target_feature(enable = "neon")]
pub fn vsetq_lane_u32(a: u32, b: uint32x4_t, const LANE: i32) -> uint32x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsetq_lane_u64)
#[target_feature(enable = "neon")]
pub fn vsetq_lane_u64(a: u64, b: uint64x2_t, const LANE: i32) -> uint64x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vset_lane_u64)
#[target_feature(enable = "neon")]
pub fn vset_lane_u64(a: u64, b: uint64x1_t, const LANE: i32) -> uint64x1_t;
```

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vset_lane_p8)
#[target_feature(enable = "neon")]
pub fn vset_lane_p8(a: u8, b: poly8x8_t, const LANE: i32) -> poly8x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsetq_lane_p8)
#[target_feature(enable = "neon")]
pub fn vsetq_lane_p8(a: u8, b: poly8x16_t, const LANE: i32) -> poly8x16_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vset_lane_p16)
#[target_feature(enable = "neon")]
pub fn vset_lane_p16(a: u16, b: poly16x4_t, const LANE: i32) -> poly16x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsetq_lane_p16)
#[target_feature(enable = "neon")]
pub fn vsetq_lane_p16(a: u16, b: poly16x8_t, const LANE: i32) -> poly16x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vset_lane_p64)
#[target_feature(enable = "neon,aes")]
pub fn vset_lane_p64(a: u64, b: poly64x1_t, const LANE: i32) -> poly64x1_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsetq_lane_p64)
#[target_feature(enable = "neon,aes")]
pub fn vsetq_lane_p64(a: u64, b: poly64x2_t, const LANE: i32) -> poly64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L53897).
