# AArch64 NEON `vqrdmlah_lane_s16` and `vqrdmlah_laneq_s16` with their `q` forms: accumulating rounded doubling products by a lane

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vqrdmlah`

```rust
/// Signed saturating rounding doubling multiply accumulate returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlah_lane_s16)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlah_lane_s16(
    a: int16x4_t,
    b: int16x4_t,
    c: int16x4_t,
    const LANE: i32,
) -> int16x4_t;

/// Signed saturating rounding doubling multiply accumulate returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlah_laneq_s16)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlah_laneq_s16(
    a: int16x4_t,
    b: int16x4_t,
    c: int16x8_t,
    const LANE: i32,
) -> int16x4_t;

/// Signed saturating rounding doubling multiply accumulate returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlahq_lane_s16)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlahq_lane_s16(
    a: int16x8_t,
    b: int16x8_t,
    c: int16x4_t,
    const LANE: i32,
) -> int16x8_t;
```

```rust
/// Signed saturating rounding doubling multiply accumulate returning high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vqrdmlahq_laneq_s16)
// Stable since 1.62.0
#[target_feature(enable = "rdm")]
pub fn vqrdmlahq_laneq_s16(
    a: int16x8_t,
    b: int16x8_t,
    c: int16x8_t,
    const LANE: i32,
) -> int16x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L17145).
