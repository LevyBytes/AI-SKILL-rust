# AArch64 NEON `vcopy_lane`, `vcopy_laneq` and their `vcopyq` forms for `f32` and `f64`: copying one lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcopy_lane`, `vcopyq_lane`, `vcopy_laneq` and `vcopyq_laneq` for `f32`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_lane_f32)
#[target_feature(enable = "neon")]
pub fn vcopy_lane_f32(
    a: float32x2_t,
    const LANE1: i32,
    b: float32x2_t,
    const LANE2: i32,
) -> float32x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vcopy_laneq_f32(
    a: float32x2_t,
    const LANE1: i32,
    b: float32x4_t,
    const LANE2: i32,
) -> float32x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_lane_f32)
#[target_feature(enable = "neon")]
pub fn vcopyq_lane_f32(
    a: float32x4_t,
    const LANE1: i32,
    b: float32x2_t,
    const LANE2: i32,
) -> float32x4_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vcopyq_laneq_f32(
    a: float32x4_t,
    const LANE1: i32,
    b: float32x4_t,
    const LANE2: i32,
) -> float32x4_t;
```

## `vcopy_lane`, `vcopyq_lane`, `vcopy_laneq` and `vcopyq_laneq` for `f64`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_lane_f64)
#[target_feature(enable = "neon")]
pub fn vcopy_lane_f64(
    _a: float64x1_t,
    const LANE1: i32,
    b: float64x1_t,
    const LANE2: i32,
) -> float64x1_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vcopy_laneq_f64(
    _a: float64x1_t,
    const LANE1: i32,
    b: float64x2_t,
    const LANE2: i32,
) -> float64x1_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_lane_f64)
#[target_feature(enable = "neon")]
pub fn vcopyq_lane_f64(
    a: float64x2_t,
    const LANE1: i32,
    b: float64x1_t,
    const LANE2: i32,
) -> float64x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_laneq_f64)
#[target_feature(enable = "neon")]
pub fn vcopyq_laneq_f64(
    a: float64x2_t,
    const LANE1: i32,
    b: float64x2_t,
    const LANE2: i32,
) -> float64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L4616).
