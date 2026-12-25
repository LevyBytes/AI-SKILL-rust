# AArch64 NEON `vcopy_lane`, `vcopy_laneq` and their `vcopyq` forms for `s32` and `u32`: copying one lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcopy_lane`, `vcopyq_lane`, `vcopy_laneq` and `vcopyq_laneq` for `s32`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_lane_s32)
#[target_feature(enable = "neon")]
pub fn vcopy_lane_s32(
    a: int32x2_t,
    const LANE1: i32,
    b: int32x2_t,
    const LANE2: i32,
) -> int32x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vcopy_laneq_s32(
    a: int32x2_t,
    const LANE1: i32,
    b: int32x4_t,
    const LANE2: i32,
) -> int32x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_lane_s32)
#[target_feature(enable = "neon")]
pub fn vcopyq_lane_s32(
    a: int32x4_t,
    const LANE1: i32,
    b: int32x2_t,
    const LANE2: i32,
) -> int32x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_laneq_s32)
#[target_feature(enable = "neon")]
pub fn vcopyq_laneq_s32(
    a: int32x4_t,
    const LANE1: i32,
    b: int32x4_t,
    const LANE2: i32,
) -> int32x4_t;
```

## `vcopy_lane`, `vcopyq_lane`, `vcopy_laneq` and `vcopyq_laneq` for `u32`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_lane_u32)
#[target_feature(enable = "neon")]
pub fn vcopy_lane_u32(
    a: uint32x2_t,
    const LANE1: i32,
    b: uint32x2_t,
    const LANE2: i32,
) -> uint32x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vcopy_laneq_u32(
    a: uint32x2_t,
    const LANE1: i32,
    b: uint32x4_t,
    const LANE2: i32,
) -> uint32x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_lane_u32)
#[target_feature(enable = "neon")]
pub fn vcopyq_lane_u32(
    a: uint32x4_t,
    const LANE1: i32,
    b: uint32x2_t,
    const LANE2: i32,
) -> uint32x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_laneq_u32)
#[target_feature(enable = "neon")]
pub fn vcopyq_laneq_u32(
    a: uint32x4_t,
    const LANE1: i32,
    b: uint32x4_t,
    const LANE2: i32,
) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L4664).
