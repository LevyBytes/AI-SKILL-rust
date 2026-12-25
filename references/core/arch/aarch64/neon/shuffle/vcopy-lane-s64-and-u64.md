# AArch64 NEON `vcopy_lane`, `vcopy_laneq` and their `vcopyq` forms for `s64` and `u64`: copying one lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcopy_lane`, `vcopyq_lane`, `vcopy_laneq` and `vcopyq_laneq` for `s64`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_lane_s64)
#[target_feature(enable = "neon")]
pub fn vcopy_lane_s64(
    _a: int64x1_t,
    const LANE1: i32,
    b: int64x1_t,
    const LANE2: i32,
) -> int64x1_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_laneq_s64)
#[target_feature(enable = "neon")]
pub fn vcopy_laneq_s64(
    _a: int64x1_t,
    const LANE1: i32,
    b: int64x2_t,
    const LANE2: i32,
) -> int64x1_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_lane_s64)
#[target_feature(enable = "neon")]
pub fn vcopyq_lane_s64(
    a: int64x2_t,
    const LANE1: i32,
    b: int64x1_t,
    const LANE2: i32,
) -> int64x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_laneq_s64)
#[target_feature(enable = "neon")]
pub fn vcopyq_laneq_s64(
    a: int64x2_t,
    const LANE1: i32,
    b: int64x2_t,
    const LANE2: i32,
) -> int64x2_t;
```

## `vcopy_lane`, `vcopyq_lane`, `vcopy_laneq` and `vcopyq_laneq` for `u64`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_lane_u64)
#[target_feature(enable = "neon")]
pub fn vcopy_lane_u64(
    _a: uint64x1_t,
    const LANE1: i32,
    b: uint64x1_t,
    const LANE2: i32,
) -> uint64x1_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_laneq_u64)
#[target_feature(enable = "neon")]
pub fn vcopy_laneq_u64(
    _a: uint64x1_t,
    const LANE1: i32,
    b: uint64x2_t,
    const LANE2: i32,
) -> uint64x1_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_lane_u64)
#[target_feature(enable = "neon")]
pub fn vcopyq_lane_u64(
    a: uint64x2_t,
    const LANE1: i32,
    b: uint64x1_t,
    const LANE2: i32,
) -> uint64x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_laneq_u64)
#[target_feature(enable = "neon")]
pub fn vcopyq_laneq_u64(
    a: uint64x2_t,
    const LANE1: i32,
    b: uint64x2_t,
    const LANE2: i32,
) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L4775).
