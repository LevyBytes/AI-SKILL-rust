# SVE: counting leading zeros with `svclz` on `s8` to `s64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svclz`

```rust
/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclz[_s8]_m)
#[target_feature(enable = "sve")]
pub fn svclz_s8_m(inactive: svuint8_t, pg: svbool_t, op: svint8_t) -> svuint8_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclz[_s8]_x)
#[target_feature(enable = "sve")]
pub fn svclz_s8_x(pg: svbool_t, op: svint8_t) -> svuint8_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclz[_s8]_z)
#[target_feature(enable = "sve")]
pub fn svclz_s8_z(pg: svbool_t, op: svint8_t) -> svuint8_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclz[_s16]_m)
#[target_feature(enable = "sve")]
pub fn svclz_s16_m(inactive: svuint16_t, pg: svbool_t, op: svint16_t) -> svuint16_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclz[_s16]_x)
#[target_feature(enable = "sve")]
pub fn svclz_s16_x(pg: svbool_t, op: svint16_t) -> svuint16_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclz[_s16]_z)
#[target_feature(enable = "sve")]
pub fn svclz_s16_z(pg: svbool_t, op: svint16_t) -> svuint16_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclz[_s32]_m)
#[target_feature(enable = "sve")]
pub fn svclz_s32_m(inactive: svuint32_t, pg: svbool_t, op: svint32_t) -> svuint32_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclz[_s32]_x)
#[target_feature(enable = "sve")]
pub fn svclz_s32_x(pg: svbool_t, op: svint32_t) -> svuint32_t;
```

```rust
/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclz[_s32]_z)
#[target_feature(enable = "sve")]
pub fn svclz_s32_z(pg: svbool_t, op: svint32_t) -> svuint32_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclz[_s64]_m)
#[target_feature(enable = "sve")]
pub fn svclz_s64_m(inactive: svuint64_t, pg: svbool_t, op: svint64_t) -> svuint64_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclz[_s64]_x)
#[target_feature(enable = "sve")]
pub fn svclz_s64_x(pg: svbool_t, op: svint64_t) -> svuint64_t;

/// Count leading zero bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svclz[_s64]_z)
#[target_feature(enable = "sve")]
pub fn svclz_s64_z(pg: svbool_t, op: svint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L4209).
