# SVE: counting active lanes with `svcntp`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svcntp`

```rust
/// Count set predicate bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcntp_b8)
#[target_feature(enable = "sve")]
pub fn svcntp_b8(pg: svbool_t, op: svbool_t) -> u64;

/// Count set predicate bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcntp_b16)
#[target_feature(enable = "sve")]
pub fn svcntp_b16(pg: svbool_t, op: svbool_t) -> u64;

/// Count set predicate bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcntp_b32)
#[target_feature(enable = "sve")]
pub fn svcntp_b32(pg: svbool_t, op: svbool_t) -> u64;

/// Count set predicate bits
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svcntp_b64)
#[target_feature(enable = "sve")]
pub fn svcntp_b64(pg: svbool_t, op: svbool_t) -> u64;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L7198).
