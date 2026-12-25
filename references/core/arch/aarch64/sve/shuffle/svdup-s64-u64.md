# SVE: broadcasting `s64` and `u64` values with `svdup_lane` and `svdup_n`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svdup` on `s64`

```rust
/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup_lane[_s64])
#[target_feature(enable = "sve")]
pub fn svdup_lane_s64(data: svint64_t, index: u64) -> svint64_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s64)
#[target_feature(enable = "sve")]
pub fn svdup_n_s64(op: i64) -> svint64_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s64_m)
#[target_feature(enable = "sve")]
pub fn svdup_n_s64_m(inactive: svint64_t, pg: svbool_t, op: i64) -> svint64_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s64_x)
#[target_feature(enable = "sve")]
pub fn svdup_n_s64_x(pg: svbool_t, op: i64) -> svint64_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s64_z)
#[target_feature(enable = "sve")]
pub fn svdup_n_s64_z(pg: svbool_t, op: i64) -> svint64_t;
```

## `svdup` on `u64`

```rust
/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup_lane[_u64])
#[target_feature(enable = "sve")]
pub fn svdup_lane_u64(data: svuint64_t, index: u64) -> svuint64_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u64)
#[target_feature(enable = "sve")]
pub fn svdup_n_u64(op: u64) -> svuint64_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u64_m)
#[target_feature(enable = "sve")]
pub fn svdup_n_u64_m(inactive: svuint64_t, pg: svbool_t, op: u64) -> svuint64_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u64_x)
#[target_feature(enable = "sve")]
pub fn svdup_n_u64_x(pg: svbool_t, op: u64) -> svuint64_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u64_z)
#[target_feature(enable = "sve")]
pub fn svdup_n_u64_z(pg: svbool_t, op: u64) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L9116).
