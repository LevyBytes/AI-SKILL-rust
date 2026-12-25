# SVE2: reversed halving subtraction with `svhsubr` on `s8` and `s16`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svhsubr`

```rust
/// Halving subtract reversed
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhsubr[_s8]_m)
#[target_feature(enable = "sve,sve2")]
pub fn svhsubr_s8_m(pg: svbool_t, op1: svint8_t, op2: svint8_t) -> svint8_t;

/// Halving subtract reversed
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhsubr[_n_s8]_m)
#[target_feature(enable = "sve,sve2")]
pub fn svhsubr_n_s8_m(pg: svbool_t, op1: svint8_t, op2: i8) -> svint8_t;

/// Halving subtract reversed
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhsubr[_s8]_x)
#[target_feature(enable = "sve,sve2")]
pub fn svhsubr_s8_x(pg: svbool_t, op1: svint8_t, op2: svint8_t) -> svint8_t;

/// Halving subtract reversed
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhsubr[_n_s8]_x)
#[target_feature(enable = "sve,sve2")]
pub fn svhsubr_n_s8_x(pg: svbool_t, op1: svint8_t, op2: i8) -> svint8_t;

/// Halving subtract reversed
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhsubr[_s8]_z)
#[target_feature(enable = "sve,sve2")]
pub fn svhsubr_s8_z(pg: svbool_t, op1: svint8_t, op2: svint8_t) -> svint8_t;

/// Halving subtract reversed
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhsubr[_n_s8]_z)
#[target_feature(enable = "sve,sve2")]
pub fn svhsubr_n_s8_z(pg: svbool_t, op1: svint8_t, op2: i8) -> svint8_t;

/// Halving subtract reversed
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhsubr[_s16]_m)
#[target_feature(enable = "sve,sve2")]
pub fn svhsubr_s16_m(pg: svbool_t, op1: svint16_t, op2: svint16_t) -> svint16_t;

/// Halving subtract reversed
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhsubr[_n_s16]_m)
#[target_feature(enable = "sve,sve2")]
pub fn svhsubr_n_s16_m(pg: svbool_t, op1: svint16_t, op2: i16) -> svint16_t;
```

```rust
/// Halving subtract reversed
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhsubr[_s16]_x)
#[target_feature(enable = "sve,sve2")]
pub fn svhsubr_s16_x(pg: svbool_t, op1: svint16_t, op2: svint16_t) -> svint16_t;

/// Halving subtract reversed
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhsubr[_n_s16]_x)
#[target_feature(enable = "sve,sve2")]
pub fn svhsubr_n_s16_x(pg: svbool_t, op1: svint16_t, op2: i16) -> svint16_t;

/// Halving subtract reversed
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhsubr[_s16]_z)
#[target_feature(enable = "sve,sve2")]
pub fn svhsubr_s16_z(pg: svbool_t, op1: svint16_t, op2: svint16_t) -> svint16_t;

/// Halving subtract reversed
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhsubr[_n_s16]_z)
#[target_feature(enable = "sve,sve2")]
pub fn svhsubr_n_s16_z(pg: svbool_t, op1: svint16_t, op2: i16) -> svint16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L5060).
