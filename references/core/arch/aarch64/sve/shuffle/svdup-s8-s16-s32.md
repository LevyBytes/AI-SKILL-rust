# SVE: broadcasting `s8`, `s16` and `s32` values with `svdup_lane` and `svdup_n`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svdup`

```rust
/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup_lane[_s8])
#[target_feature(enable = "sve")]
pub fn svdup_lane_s8(data: svint8_t, index: u8) -> svint8_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s8)
#[target_feature(enable = "sve")]
pub fn svdup_n_s8(op: i8) -> svint8_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s8_m)
#[target_feature(enable = "sve")]
pub fn svdup_n_s8_m(inactive: svint8_t, pg: svbool_t, op: i8) -> svint8_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s8_x)
#[target_feature(enable = "sve")]
pub fn svdup_n_s8_x(pg: svbool_t, op: i8) -> svint8_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s8_z)
#[target_feature(enable = "sve")]
pub fn svdup_n_s8_z(pg: svbool_t, op: i8) -> svint8_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup_lane[_s16])
#[target_feature(enable = "sve")]
pub fn svdup_lane_s16(data: svint16_t, index: u16) -> svint16_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s16)
#[target_feature(enable = "sve")]
pub fn svdup_n_s16(op: i16) -> svint16_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s16_m)
#[target_feature(enable = "sve")]
pub fn svdup_n_s16_m(inactive: svint16_t, pg: svbool_t, op: i16) -> svint16_t;
```

```rust
/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s16_x)
#[target_feature(enable = "sve")]
pub fn svdup_n_s16_x(pg: svbool_t, op: i16) -> svint16_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s16_z)
#[target_feature(enable = "sve")]
pub fn svdup_n_s16_z(pg: svbool_t, op: i16) -> svint16_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup_lane[_s32])
#[target_feature(enable = "sve")]
pub fn svdup_lane_s32(data: svint32_t, index: u32) -> svint32_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s32)
#[target_feature(enable = "sve")]
pub fn svdup_n_s32(op: i32) -> svint32_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s32_m)
#[target_feature(enable = "sve")]
pub fn svdup_n_s32_m(inactive: svint32_t, pg: svbool_t, op: i32) -> svint32_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s32_x)
#[target_feature(enable = "sve")]
pub fn svdup_n_s32_x(pg: svbool_t, op: i32) -> svint32_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_s32_z)
#[target_feature(enable = "sve")]
pub fn svdup_n_s32_z(pg: svbool_t, op: i32) -> svint32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L9089).
