# SVE: saturating increments of signed counters by active lanes with `svqincp`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqincp`

```rust
/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_s32]_b8)
#[target_feature(enable = "sve")]
pub fn svqincp_n_s32_b8(op: i32, pg: svbool_t) -> i32;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_s32]_b16)
#[target_feature(enable = "sve")]
pub fn svqincp_n_s32_b16(op: i32, pg: svbool_t) -> i32;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_s32]_b32)
#[target_feature(enable = "sve")]
pub fn svqincp_n_s32_b32(op: i32, pg: svbool_t) -> i32;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_s32]_b64)
#[target_feature(enable = "sve")]
pub fn svqincp_n_s32_b64(op: i32, pg: svbool_t) -> i32;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_s64]_b8)
#[target_feature(enable = "sve")]
pub fn svqincp_n_s64_b8(op: i64, pg: svbool_t) -> i64;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_s64]_b16)
#[target_feature(enable = "sve")]
pub fn svqincp_n_s64_b16(op: i64, pg: svbool_t) -> i64;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_s64]_b32)
#[target_feature(enable = "sve")]
pub fn svqincp_n_s64_b32(op: i64, pg: svbool_t) -> i64;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_s64]_b64)
#[target_feature(enable = "sve")]
pub fn svqincp_n_s64_b64(op: i64, pg: svbool_t) -> i64;
```

```rust
/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_s16])
#[target_feature(enable = "sve")]
pub fn svqincp_s16(op: svint16_t, pg: svbool_t) -> svint16_t;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_s32])
#[target_feature(enable = "sve")]
pub fn svqincp_s32(op: svint32_t, pg: svbool_t) -> svint32_t;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_s64])
#[target_feature(enable = "sve")]
pub fn svqincp_s64(op: svint64_t, pg: svbool_t) -> svint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L33520).
