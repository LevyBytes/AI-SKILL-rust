# AArch64 NEON `vqrdmlsh_lane_s32` and `vqrdmlsh_laneq_s32` with their `q` forms: subtracting rounded doubling products by a lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqrdmlsh`

```rust
/// Signed saturating rounding doubling multiply subtract returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlsh_lane_s32)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlsh_lane_s32(
    a: int32x2_t,
    b: int32x2_t,
    c: int32x2_t,
    const LANE: i32,
) -> int32x2_t;

/// Signed saturating rounding doubling multiply subtract returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlsh_laneq_s32)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlsh_laneq_s32(
    a: int32x2_t,
    b: int32x2_t,
    c: int32x4_t,
    const LANE: i32,
) -> int32x2_t;

/// Signed saturating rounding doubling multiply subtract returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlshq_lane_s32)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlshq_lane_s32(
    a: int32x4_t,
    b: int32x4_t,
    c: int32x2_t,
    const LANE: i32,
) -> int32x4_t;
```

```rust
/// Signed saturating rounding doubling multiply subtract returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlshq_laneq_s32)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlshq_laneq_s32(
    a: int32x4_t,
    b: int32x4_t,
    c: int32x4_t,
    const LANE: i32,
) -> int32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L17385).
