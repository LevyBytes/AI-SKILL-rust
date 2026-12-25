# SVE: less than or equal comparison with `svcmple` on `u8` to `u64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcmple`

```rust
/// Compare less than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcmple[_u8])
#[target_feature(enable = "sve")]
pub fn svcmple_u8(pg: svbool_t, op1: svuint8_t, op2: svuint8_t) -> svbool_t;

/// Compare less than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcmple[_n_u8])
#[target_feature(enable = "sve")]
pub fn svcmple_n_u8(pg: svbool_t, op1: svuint8_t, op2: u8) -> svbool_t;

/// Compare less than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcmple[_u16])
#[target_feature(enable = "sve")]
pub fn svcmple_u16(pg: svbool_t, op1: svuint16_t, op2: svuint16_t) -> svbool_t;

/// Compare less than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcmple[_n_u16])
#[target_feature(enable = "sve")]
pub fn svcmple_n_u16(pg: svbool_t, op1: svuint16_t, op2: u16) -> svbool_t;

/// Compare less than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcmple[_u32])
#[target_feature(enable = "sve")]
pub fn svcmple_u32(pg: svbool_t, op1: svuint32_t, op2: svuint32_t) -> svbool_t;

/// Compare less than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcmple[_n_u32])
#[target_feature(enable = "sve")]
pub fn svcmple_n_u32(pg: svbool_t, op1: svuint32_t, op2: u32) -> svbool_t;

/// Compare less than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcmple[_u64])
#[target_feature(enable = "sve")]
pub fn svcmple_u64(pg: svbool_t, op1: svuint64_t, op2: svuint64_t) -> svbool_t;

/// Compare less than or equal to
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcmple[_n_u64])
#[target_feature(enable = "sve")]
pub fn svcmple_n_u64(pg: svbool_t, op1: svuint64_t, op2: u64) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L5708).
