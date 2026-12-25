# SVE: broadcasting `u8`, `u16` and `u32` values with `svdup_lane` and `svdup_n`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svdup`

```rust
/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup_lane[_u8])
#[target_feature(enable = "sve")]
pub fn svdup_lane_u8(data: svuint8_t, index: u8) -> svuint8_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u8)
#[target_feature(enable = "sve")]
pub fn svdup_n_u8(op: u8) -> svuint8_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u8_m)
#[target_feature(enable = "sve")]
pub fn svdup_n_u8_m(inactive: svuint8_t, pg: svbool_t, op: u8) -> svuint8_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u8_x)
#[target_feature(enable = "sve")]
pub fn svdup_n_u8_x(pg: svbool_t, op: u8) -> svuint8_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u8_z)
#[target_feature(enable = "sve")]
pub fn svdup_n_u8_z(pg: svbool_t, op: u8) -> svuint8_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup_lane[_u16])
#[target_feature(enable = "sve")]
pub fn svdup_lane_u16(data: svuint16_t, index: u16) -> svuint16_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u16)
#[target_feature(enable = "sve")]
pub fn svdup_n_u16(op: u16) -> svuint16_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u16_m)
#[target_feature(enable = "sve")]
pub fn svdup_n_u16_m(inactive: svuint16_t, pg: svbool_t, op: u16) -> svuint16_t;
```

```rust
/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u16_x)
#[target_feature(enable = "sve")]
pub fn svdup_n_u16_x(pg: svbool_t, op: u16) -> svuint16_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u16_z)
#[target_feature(enable = "sve")]
pub fn svdup_n_u16_z(pg: svbool_t, op: u16) -> svuint16_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup_lane[_u32])
#[target_feature(enable = "sve")]
pub fn svdup_lane_u32(data: svuint32_t, index: u32) -> svuint32_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u32)
#[target_feature(enable = "sve")]
pub fn svdup_n_u32(op: u32) -> svuint32_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u32_m)
#[target_feature(enable = "sve")]
pub fn svdup_n_u32_m(inactive: svuint32_t, pg: svbool_t, op: u32) -> svuint32_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u32_x)
#[target_feature(enable = "sve")]
pub fn svdup_n_u32_x(pg: svbool_t, op: u32) -> svuint32_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_u32_z)
#[target_feature(enable = "sve")]
pub fn svdup_n_u32_z(pg: svbool_t, op: u32) -> svuint32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L9125).
