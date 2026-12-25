# SVE: extending the low 8 bits with `svextb` on `u16` to `u64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svextb`

```rust
/// Zero-extend the low 8 bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svextb[_u16]_m)
#[target_feature(enable = "sve")]
pub fn svextb_u16_m(inactive: svuint16_t, pg: svbool_t, op: svuint16_t) -> svuint16_t;

/// Zero-extend the low 8 bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svextb[_u16]_x)
#[target_feature(enable = "sve")]
pub fn svextb_u16_x(pg: svbool_t, op: svuint16_t) -> svuint16_t;

/// Zero-extend the low 8 bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svextb[_u16]_z)
#[target_feature(enable = "sve")]
pub fn svextb_u16_z(pg: svbool_t, op: svuint16_t) -> svuint16_t;

/// Zero-extend the low 8 bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svextb[_u32]_m)
#[target_feature(enable = "sve")]
pub fn svextb_u32_m(inactive: svuint32_t, pg: svbool_t, op: svuint32_t) -> svuint32_t;

/// Zero-extend the low 8 bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svextb[_u32]_x)
#[target_feature(enable = "sve")]
pub fn svextb_u32_x(pg: svbool_t, op: svuint32_t) -> svuint32_t;

/// Zero-extend the low 8 bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svextb[_u32]_z)
#[target_feature(enable = "sve")]
pub fn svextb_u32_z(pg: svbool_t, op: svuint32_t) -> svuint32_t;

/// Zero-extend the low 8 bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svextb[_u64]_m)
#[target_feature(enable = "sve")]
pub fn svextb_u64_m(inactive: svuint64_t, pg: svbool_t, op: svuint64_t) -> svuint64_t;

/// Zero-extend the low 8 bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svextb[_u64]_x)
#[target_feature(enable = "sve")]
pub fn svextb_u64_x(pg: svbool_t, op: svuint64_t) -> svuint64_t;
```

```rust
/// Zero-extend the low 8 bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svextb[_u64]_z)
#[target_feature(enable = "sve")]
pub fn svextb_u64_z(pg: svbool_t, op: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L10957).
