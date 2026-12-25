# AArch64 NEON `vcopy_lane`, `vcopy_laneq` and their `vcopyq` forms for `s16` and `u16`: copying one lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcopy_lane`, `vcopyq_lane`, `vcopy_laneq` and `vcopyq_laneq` for `s16`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_lane_s16)
#[target_feature(enable = "neon")]
pub fn vcopy_lane_s16(
    a: int16x4_t,
    const LANE1: i32,
    b: int16x4_t,
    const LANE2: i32,
) -> int16x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vcopy_laneq_s16(
    a: int16x4_t,
    const LANE1: i32,
    b: int16x8_t,
    const LANE2: i32,
) -> int16x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_lane_s16)
#[target_feature(enable = "neon")]
pub fn vcopyq_lane_s16(
    a: int16x8_t,
    const LANE1: i32,
    b: int16x4_t,
    const LANE2: i32,
) -> int16x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_laneq_s16)
#[target_feature(enable = "neon")]
pub fn vcopyq_laneq_s16(
    a: int16x8_t,
    const LANE1: i32,
    b: int16x8_t,
    const LANE2: i32,
) -> int16x8_t;
```

## `vcopy_lane`, `vcopyq_lane`, `vcopy_laneq` and `vcopyq_laneq` for `u16`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_lane_u16)
#[target_feature(enable = "neon")]
pub fn vcopy_lane_u16(
    a: uint16x4_t,
    const LANE1: i32,
    b: uint16x4_t,
    const LANE2: i32,
) -> uint16x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vcopy_laneq_u16(
    a: uint16x4_t,
    const LANE1: i32,
    b: uint16x8_t,
    const LANE2: i32,
) -> uint16x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_lane_u16)
#[target_feature(enable = "neon")]
pub fn vcopyq_lane_u16(
    a: uint16x8_t,
    const LANE1: i32,
    b: uint16x4_t,
    const LANE2: i32,
) -> uint16x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_laneq_u16)
#[target_feature(enable = "neon")]
pub fn vcopyq_laneq_u16(
    a: uint16x8_t,
    const LANE1: i32,
    b: uint16x8_t,
    const LANE2: i32,
) -> uint16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L4649).
