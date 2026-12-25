# SVE2: histogram counts with `svhistcnt` and `svhistseg`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svhistcnt`

```rust
/// Count matching elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhistcnt[_s32]_z)
#[target_feature(enable = "sve,sve2")]
pub fn svhistcnt_s32_z(pg: svbool_t, op1: svint32_t, op2: svint32_t) -> svuint32_t;

/// Count matching elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhistcnt[_s64]_z)
#[target_feature(enable = "sve,sve2")]
pub fn svhistcnt_s64_z(pg: svbool_t, op1: svint64_t, op2: svint64_t) -> svuint64_t;

/// Count matching elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhistcnt[_u32]_z)
#[target_feature(enable = "sve,sve2")]
pub fn svhistcnt_u32_z(pg: svbool_t, op1: svuint32_t, op2: svuint32_t) -> svuint32_t;

/// Count matching elements
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhistcnt[_u64]_z)
#[target_feature(enable = "sve,sve2")]
pub fn svhistcnt_u64_z(pg: svbool_t, op1: svuint64_t, op2: svuint64_t) -> svuint64_t;
```

## `svhistseg`

```rust
/// Count matching elements in 128-bit segments
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhistseg[_s8])
#[target_feature(enable = "sve,sve2")]
pub fn svhistseg_s8(op1: svint8_t, op2: svint8_t) -> svuint8_t;

/// Count matching elements in 128-bit segments
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svhistseg[_u8])
#[target_feature(enable = "sve,sve2")]
pub fn svhistseg_u8(op1: svuint8_t, op2: svuint8_t) -> svuint8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L4521).
