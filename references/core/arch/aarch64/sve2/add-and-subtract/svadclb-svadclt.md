# SVE2: long addition with carry with `svadclb` and `svadclt`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svadclb`

```rust
/// Add with carry long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadclb[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svadclb_u32(op1: svuint32_t, op2: svuint32_t, op3: svuint32_t) -> svuint32_t;

/// Add with carry long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadclb[_n_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svadclb_n_u32(op1: svuint32_t, op2: svuint32_t, op3: u32) -> svuint32_t;

/// Add with carry long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadclb[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svadclb_u64(op1: svuint64_t, op2: svuint64_t, op3: svuint64_t) -> svuint64_t;

/// Add with carry long (bottom)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadclb[_n_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svadclb_n_u64(op1: svuint64_t, op2: svuint64_t, op3: u64) -> svuint64_t;
```

## `svadclt`

```rust
/// Add with carry long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadclt[_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svadclt_u32(op1: svuint32_t, op2: svuint32_t, op3: svuint32_t) -> svuint32_t;

/// Add with carry long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadclt[_n_u32])
#[target_feature(enable = "sve,sve2")]
pub fn svadclt_n_u32(op1: svuint32_t, op2: svuint32_t, op3: u32) -> svuint32_t;

/// Add with carry long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadclt[_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svadclt_u64(op1: svuint64_t, op2: svuint64_t, op3: svuint64_t) -> svuint64_t;

/// Add with carry long (top)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svadclt[_n_u64])
#[target_feature(enable = "sve,sve2")]
pub fn svadclt_n_u64(op1: svuint64_t, op2: svuint64_t, op3: u64) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L911).
