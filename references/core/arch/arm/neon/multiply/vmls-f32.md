# NEON `vmls`, `vmls_n` and `vmls_lane` for `f32`: multiply-subtract

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vmls`

```rust
/// Floating-point multiply-subtract from accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmls_f32)
#[target_feature(enable = "neon")]
pub fn vmls_f32(a: float32x2_t, b: float32x2_t, c: float32x2_t) -> float32x2_t;

/// Floating-point multiply-subtract from accumulator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsq_f32)
#[target_feature(enable = "neon")]
pub fn vmlsq_f32(a: float32x4_t, b: float32x4_t, c: float32x4_t) -> float32x4_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmls_lane_f32)
#[target_feature(enable = "neon")]
pub fn vmls_lane_f32(
    a: float32x2_t,
    b: float32x2_t,
    c: float32x2_t,
    const LANE: i32,
) -> float32x2_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmls_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vmls_laneq_f32(
    a: float32x2_t,
    b: float32x2_t,
    c: float32x4_t,
    const LANE: i32,
) -> float32x2_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsq_lane_f32)
#[target_feature(enable = "neon")]
pub fn vmlsq_lane_f32(
    a: float32x4_t,
    b: float32x4_t,
    c: float32x2_t,
    const LANE: i32,
) -> float32x4_t;
```

```rust
/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsq_laneq_f32)
#[target_feature(enable = "neon")]
pub fn vmlsq_laneq_f32(
    a: float32x4_t,
    b: float32x4_t,
    c: float32x4_t,
    const LANE: i32,
) -> float32x4_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmls_n_f32)
#[target_feature(enable = "neon")]
pub fn vmls_n_f32(a: float32x2_t, b: float32x2_t, c: f32) -> float32x2_t;

/// Vector multiply subtract with scalar
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vmlsq_n_f32)
#[target_feature(enable = "neon")]
pub fn vmlsq_n_f32(a: float32x4_t, b: float32x4_t, c: f32) -> float32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L30118).
