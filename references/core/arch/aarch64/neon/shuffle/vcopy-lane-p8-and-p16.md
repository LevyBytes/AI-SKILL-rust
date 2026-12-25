# AArch64 NEON `vcopy_lane`, `vcopy_laneq` and their `vcopyq` forms for `p8` and `p16`: copying one lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcopy_lane`, `vcopyq_lane`, `vcopy_laneq` and `vcopyq_laneq` for `p8`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_lane_p8)
#[target_feature(enable = "neon")]
pub fn vcopy_lane_p8(
    a: poly8x8_t,
    const LANE1: i32,
    b: poly8x8_t,
    const LANE2: i32,
) -> poly8x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_laneq_p8)
#[target_feature(enable = "neon")]
pub fn vcopy_laneq_p8(
    a: poly8x8_t,
    const LANE1: i32,
    b: poly8x16_t,
    const LANE2: i32,
) -> poly8x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_lane_p8)
#[target_feature(enable = "neon")]
pub fn vcopyq_lane_p8(
    a: poly8x16_t,
    const LANE1: i32,
    b: poly8x8_t,
    const LANE2: i32,
) -> poly8x16_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_laneq_p8)
#[target_feature(enable = "neon")]
pub fn vcopyq_laneq_p8(
    a: poly8x16_t,
    const LANE1: i32,
    b: poly8x16_t,
    const LANE2: i32,
) -> poly8x16_t;
```

## `vcopy_lane`, `vcopyq_lane`, `vcopy_laneq` and `vcopyq_laneq` for `p16`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_lane_p16)
#[target_feature(enable = "neon")]
pub fn vcopy_lane_p16(
    a: poly16x4_t,
    const LANE1: i32,
    b: poly16x4_t,
    const LANE2: i32,
) -> poly16x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_laneq_p16)
#[target_feature(enable = "neon")]
pub fn vcopy_laneq_p16(
    a: poly16x4_t,
    const LANE1: i32,
    b: poly16x8_t,
    const LANE2: i32,
) -> poly16x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_lane_p16)
#[target_feature(enable = "neon")]
pub fn vcopyq_lane_p16(
    a: poly16x8_t,
    const LANE1: i32,
    b: poly16x4_t,
    const LANE2: i32,
) -> poly16x8_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_laneq_p16)
#[target_feature(enable = "neon")]
pub fn vcopyq_laneq_p16(
    a: poly16x8_t,
    const LANE1: i32,
    b: poly16x8_t,
    const LANE2: i32,
) -> poly16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L4730).
