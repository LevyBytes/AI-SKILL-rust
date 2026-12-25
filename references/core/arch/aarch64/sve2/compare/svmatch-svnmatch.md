# SVE2: detecting matching elements with `svmatch` and `svnmatch`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svmatch`

```rust
/// Detect any matching elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmatch[_s8])
#[target_feature(enable = "sve,sve2")]
pub fn svmatch_s8(pg: svbool_t, op1: svint8_t, op2: svint8_t) -> svbool_t;

/// Detect any matching elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmatch[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svmatch_s16(pg: svbool_t, op1: svint16_t, op2: svint16_t) -> svbool_t;

/// Detect any matching elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmatch[_u8])
#[target_feature(enable = "sve,sve2")]
pub fn svmatch_u8(pg: svbool_t, op1: svuint8_t, op2: svuint8_t) -> svbool_t;

/// Detect any matching elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svmatch[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svmatch_u16(pg: svbool_t, op1: svuint16_t, op2: svuint16_t) -> svbool_t;
```

## `svnmatch`

```rust
/// Detect no matching elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svnmatch[_s8])
#[target_feature(enable = "sve,sve2")]
pub fn svnmatch_s8(pg: svbool_t, op1: svint8_t, op2: svint8_t) -> svbool_t;

/// Detect no matching elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svnmatch[_s16])
#[target_feature(enable = "sve,sve2")]
pub fn svnmatch_s16(pg: svbool_t, op1: svint16_t, op2: svint16_t) -> svbool_t;

/// Detect no matching elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svnmatch[_u8])
#[target_feature(enable = "sve,sve2")]
pub fn svnmatch_u8(pg: svbool_t, op1: svuint8_t, op2: svuint8_t) -> svbool_t;

/// Detect no matching elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svnmatch[_u16])
#[target_feature(enable = "sve,sve2")]
pub fn svnmatch_u16(pg: svbool_t, op1: svuint16_t, op2: svuint16_t) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L8258).
