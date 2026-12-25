# SVE: the last active element with `svlastb`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svlastb`

```rust
/// Extract last element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlastb[_f32])
#[target_feature(enable = "sve")]
pub fn svlastb_f32(pg: svbool_t, op: svfloat32_t) -> f32;

/// Extract last element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlastb[_f64])
#[target_feature(enable = "sve")]
pub fn svlastb_f64(pg: svbool_t, op: svfloat64_t) -> f64;

/// Extract last element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlastb[_s8])
#[target_feature(enable = "sve")]
pub fn svlastb_s8(pg: svbool_t, op: svint8_t) -> i8;

/// Extract last element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlastb[_s16])
#[target_feature(enable = "sve")]
pub fn svlastb_s16(pg: svbool_t, op: svint16_t) -> i16;

/// Extract last element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlastb[_s32])
#[target_feature(enable = "sve")]
pub fn svlastb_s32(pg: svbool_t, op: svint32_t) -> i32;

/// Extract last element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlastb[_s64])
#[target_feature(enable = "sve")]
pub fn svlastb_s64(pg: svbool_t, op: svint64_t) -> i64;

/// Extract last element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlastb[_u8])
#[target_feature(enable = "sve")]
pub fn svlastb_u8(pg: svbool_t, op: svuint8_t) -> u8;

/// Extract last element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlastb[_u16])
#[target_feature(enable = "sve")]
pub fn svlastb_u16(pg: svbool_t, op: svuint16_t) -> u16;
```

```rust
/// Extract last element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlastb[_u32])
#[target_feature(enable = "sve")]
pub fn svlastb_u32(pg: svbool_t, op: svuint32_t) -> u32;

/// Extract last element
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svlastb[_u64])
#[target_feature(enable = "sve")]
pub fn svlastb_u64(pg: svbool_t, op: svuint64_t) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L11729).
