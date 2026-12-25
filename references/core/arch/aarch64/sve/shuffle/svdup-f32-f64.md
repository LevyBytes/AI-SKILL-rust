# SVE: broadcasting floats with `svdup_lane` and `svdup_n`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svdup`

```rust
/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup_lane[_f32])
#[target_feature(enable = "sve")]
pub fn svdup_lane_f32(data: svfloat32_t, index: u32) -> svfloat32_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup_lane[_f64])
#[target_feature(enable = "sve")]
pub fn svdup_lane_f64(data: svfloat64_t, index: u64) -> svfloat64_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_f32)
#[target_feature(enable = "sve")]
pub fn svdup_n_f32(op: f32) -> svfloat32_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_f64)
#[target_feature(enable = "sve")]
pub fn svdup_n_f64(op: f64) -> svfloat64_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_f32_m)
#[target_feature(enable = "sve")]
pub fn svdup_n_f32_m(inactive: svfloat32_t, pg: svbool_t, op: f32) -> svfloat32_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_f32_x)
#[target_feature(enable = "sve")]
pub fn svdup_n_f32_x(pg: svbool_t, op: f32) -> svfloat32_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_f32_z)
#[target_feature(enable = "sve")]
pub fn svdup_n_f32_z(pg: svbool_t, op: f32) -> svfloat32_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_f64_m)
#[target_feature(enable = "sve")]
pub fn svdup_n_f64_m(inactive: svfloat64_t, pg: svbool_t, op: f64) -> svfloat64_t;
```

```rust
/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_f64_x)
#[target_feature(enable = "sve")]
pub fn svdup_n_f64_x(pg: svbool_t, op: f64) -> svfloat64_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_f64_z)
#[target_feature(enable = "sve")]
pub fn svdup_n_f64_z(pg: svbool_t, op: f64) -> svfloat64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L9071).
