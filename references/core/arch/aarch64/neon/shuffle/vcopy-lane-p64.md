# AArch64 NEON `vcopy_lane`, `vcopy_laneq` and their `vcopyq` forms for `p64`: copying one lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vcopy`

```rust
/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_lane_p64)
#[target_feature(enable = "neon")]
pub fn vcopy_lane_p64(
    _a: poly64x1_t,
    const LANE1: i32,
    b: poly64x1_t,
    const LANE2: i32,
) -> poly64x1_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopy_laneq_p64)
#[target_feature(enable = "neon")]
pub fn vcopy_laneq_p64(
    _a: poly64x1_t,
    const LANE1: i32,
    b: poly64x2_t,
    const LANE2: i32,
) -> poly64x1_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_lane_p64)
#[target_feature(enable = "neon")]
pub fn vcopyq_lane_p64(
    a: poly64x2_t,
    const LANE1: i32,
    b: poly64x1_t,
    const LANE2: i32,
) -> poly64x2_t;

/// Insert vector element from another vector element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vcopyq_laneq_p64)
#[target_feature(enable = "neon")]
pub fn vcopyq_laneq_p64(
    a: poly64x2_t,
    const LANE1: i32,
    b: poly64x2_t,
    const LANE2: i32,
) -> poly64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L4805).
