# SVE2: rotate left by one and exclusive OR with `svrax1`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svrax1`

```rust
/// Bitwise rotate left by 1 and exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrax1[_s64])
#[target_feature(enable = "sve,sve2,sve2-sha3")]
pub fn svrax1_s64(op1: svint64_t, op2: svint64_t) -> svint64_t;

/// Bitwise rotate left by 1 and exclusive OR
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrax1[_u64])
#[target_feature(enable = "sve,sve2,sve2-sha3")]
pub fn svrax1_u64(op1: svuint64_t, op2: svuint64_t) -> svuint64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L16749).
