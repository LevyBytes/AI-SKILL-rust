# SVE: saturating increments of unsigned counters by active lanes with `svqincp`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svqincp`

```rust
/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_u32]_b8)
#[target_feature(enable = "sve")]
pub fn svqincp_n_u32_b8(op: u32, pg: svbool_t) -> u32;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_u32]_b16)
#[target_feature(enable = "sve")]
pub fn svqincp_n_u32_b16(op: u32, pg: svbool_t) -> u32;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_u32]_b32)
#[target_feature(enable = "sve")]
pub fn svqincp_n_u32_b32(op: u32, pg: svbool_t) -> u32;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_u32]_b64)
#[target_feature(enable = "sve")]
pub fn svqincp_n_u32_b64(op: u32, pg: svbool_t) -> u32;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_u64]_b8)
#[target_feature(enable = "sve")]
pub fn svqincp_n_u64_b8(op: u64, pg: svbool_t) -> u64;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_u64]_b16)
#[target_feature(enable = "sve")]
pub fn svqincp_n_u64_b16(op: u64, pg: svbool_t) -> u64;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_u64]_b32)
#[target_feature(enable = "sve")]
pub fn svqincp_n_u64_b32(op: u64, pg: svbool_t) -> u64;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_n_u64]_b64)
#[target_feature(enable = "sve")]
pub fn svqincp_n_u64_b64(op: u64, pg: svbool_t) -> u64;
```

```rust
/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_u16])
#[target_feature(enable = "sve")]
pub fn svqincp_u16(op: svuint16_t, pg: svbool_t) -> svuint16_t;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_u32])
#[target_feature(enable = "sve")]
pub fn svqincp_u32(op: svuint32_t, pg: svbool_t) -> svuint32_t;

/// Saturating increment by active element count
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svqincp[_u64])
#[target_feature(enable = "sve")]
pub fn svqincp_u64(op: svuint64_t, pg: svbool_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L33648).
