# SVE: dot products of mixed-sign bytes with `svsudot` and `svusdot`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svsudot`

```rust
/// Dot product (signed × unsigned)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsudot_lane[_s32])
#[target_feature(enable = "sve,i8mm")]
pub fn svsudot_lane_s32<const IMM_INDEX: i32>(
    op1: svint32_t,
    op2: svint8_t,
    op3: svuint8_t,
) -> svint32_t;

/// Dot product (signed × unsigned)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsudot[_s32])
#[target_feature(enable = "sve,i8mm")]
pub fn svsudot_s32(op1: svint32_t, op2: svint8_t, op3: svuint8_t) -> svint32_t;

/// Dot product (signed × unsigned)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svsudot[_n_s32])
#[target_feature(enable = "sve,i8mm")]
pub fn svsudot_n_s32(op1: svint32_t, op2: svint8_t, op3: u8) -> svint32_t;
```

## `svusdot`

```rust
/// Dot product (unsigned × signed)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svusdot_lane[_s32])
#[target_feature(enable = "sve,i8mm")]
pub fn svusdot_lane_s32<const IMM_INDEX: i32>(
    op1: svint32_t,
    op2: svuint8_t,
    op3: svint8_t,
) -> svint32_t;

/// Dot product (unsigned × signed)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svusdot[_s32])
#[target_feature(enable = "sve,i8mm")]
pub fn svusdot_s32(op1: svint32_t, op2: svuint8_t, op3: svint8_t) -> svint32_t;

/// Dot product (unsigned × signed)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svusdot[_n_s32])
#[target_feature(enable = "sve,i8mm")]
pub fn svusdot_n_s32(op1: svint32_t, op2: svuint8_t, op3: i8) -> svint32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L42027).
