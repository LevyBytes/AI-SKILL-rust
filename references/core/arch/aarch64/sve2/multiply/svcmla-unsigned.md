# SVE2: complex integer multiply-add with `svcmla` on `u8` to `u64`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcmla`

```rust
/// Complex multiply-add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcmla_lane[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svcmla_lane_u16<const IMM_INDEX: i32, const IMM_ROTATION: i32>(
    op1: svuint16_t,
    op2: svuint16_t,
    op3: svuint16_t,
) -> svuint16_t;

/// Complex multiply-add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcmla_lane[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svcmla_lane_u32<const IMM_INDEX: i32, const IMM_ROTATION: i32>(
    op1: svuint32_t,
    op2: svuint32_t,
    op3: svuint32_t,
) -> svuint32_t;

/// Complex multiply-add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcmla[_u8])
#[target_feature(enable = "sve,sve2")]
pub fn svcmla_u8<const IMM_ROTATION: i32>(
    op1: svuint8_t,
    op2: svuint8_t,
    op3: svuint8_t,
) -> svuint8_t;

/// Complex multiply-add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcmla[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svcmla_u16<const IMM_ROTATION: i32>(
    op1: svuint16_t,
    op2: svuint16_t,
    op3: svuint16_t,
) -> svuint16_t;
```

```rust
/// Complex multiply-add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcmla[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svcmla_u32<const IMM_ROTATION: i32>(
    op1: svuint32_t,
    op2: svuint32_t,
    op3: svuint32_t,
) -> svuint32_t;

/// Complex multiply-add with rotate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcmla[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svcmla_u64<const IMM_ROTATION: i32>(
    op1: svuint64_t,
    op2: svuint64_t,
    op3: svuint64_t,
) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L3268).
