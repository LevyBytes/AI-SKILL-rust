# SVE2: unpacking the low and high half with `svunpklo` and `svunpkhi`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svunpklo`

```rust
/// Unpack and extend low half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svunpklo[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svunpklo_s16(op: svint8_t) -> svint16_t;

/// Unpack and extend low half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svunpklo[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svunpklo_s32(op: svint16_t) -> svint32_t;

/// Unpack and extend low half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svunpklo[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svunpklo_s64(op: svint32_t) -> svint64_t;

/// Unpack and extend low half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svunpklo[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svunpklo_u16(op: svuint8_t) -> svuint16_t;

/// Unpack and extend low half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svunpklo[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svunpklo_u32(op: svuint16_t) -> svuint32_t;

/// Unpack and extend low half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svunpklo[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svunpklo_u64(op: svuint32_t) -> svuint64_t;
```

## `svunpkhi`

```rust
/// Unpack and extend high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svunpkhi[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svunpkhi_s16(op: svint8_t) -> svint16_t;

/// Unpack and extend high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svunpkhi[_s32])
#[target_feature(enable = "sve,sve2")]
pub fn svunpkhi_s32(op: svint16_t) -> svint32_t;

/// Unpack and extend high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svunpkhi[_s64])
#[target_feature(enable = "sve,sve2")]
pub fn svunpkhi_s64(op: svint32_t) -> svint64_t;

/// Unpack and extend high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svunpkhi[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svunpkhi_u16(op: svuint8_t) -> svuint16_t;

/// Unpack and extend high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svunpkhi[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svunpkhi_u32(op: svuint16_t) -> svuint32_t;

/// Unpack and extend high half
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svunpkhi[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svunpkhi_u64(op: svuint32_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L22588).
