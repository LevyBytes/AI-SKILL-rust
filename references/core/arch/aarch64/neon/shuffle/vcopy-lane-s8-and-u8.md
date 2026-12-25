# AArch64 NEON `vcopy_lane`, `vcopy_laneq` and their `vcopyq` forms for `s8` and `u8`: copying one lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcopy_lane`, `vcopyq_lane`, `vcopy_laneq` and `vcopyq_laneq` for `s8`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_lane_s8)
#[target_feature(enable = "neon")]
pub fn vcopy_lane_s8(
    a: int8x8_t,
    const LANE1: i32,
    b: int8x8_t,
    const LANE2: i32,
) -> int8x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_laneq_s8)
#[target_feature(enable = "neon")]
pub fn vcopy_laneq_s8(
    a: int8x8_t,
    const LANE1: i32,
    b: int8x16_t,
    const LANE2: i32,
) -> int8x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_lane_s8)
#[target_feature(enable = "neon")]
pub fn vcopyq_lane_s8(
    a: int8x16_t,
    const LANE1: i32,
    b: int8x8_t,
    const LANE2: i32,
) -> int8x16_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_laneq_s8)
#[target_feature(enable = "neon")]
pub fn vcopyq_laneq_s8(
    a: int8x16_t,
    const LANE1: i32,
    b: int8x16_t,
    const LANE2: i32,
) -> int8x16_t;
```

## `vcopy_lane`, `vcopyq_lane`, `vcopy_laneq` and `vcopyq_laneq` for `u8`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_lane_u8)
#[target_feature(enable = "neon")]
pub fn vcopy_lane_u8(
    a: uint8x8_t,
    const LANE1: i32,
    b: uint8x8_t,
    const LANE2: i32,
) -> uint8x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_laneq_u8)
#[target_feature(enable = "neon")]
pub fn vcopy_laneq_u8(
    a: uint8x8_t,
    const LANE1: i32,
    b: uint8x16_t,
    const LANE2: i32,
) -> uint8x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_lane_u8)
#[target_feature(enable = "neon")]
pub fn vcopyq_lane_u8(
    a: uint8x16_t,
    const LANE1: i32,
    b: uint8x8_t,
    const LANE2: i32,
) -> uint8x16_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_laneq_u8)
#[target_feature(enable = "neon")]
pub fn vcopyq_laneq_u8(
    a: uint8x16_t,
    const LANE1: i32,
    b: uint8x16_t,
    const LANE2: i32,
) -> uint8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L4634).
