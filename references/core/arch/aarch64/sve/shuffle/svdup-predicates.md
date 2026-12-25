# SVE: broadcasting a `bool` to a predicate with `svdup_n_b8` to `svdup_n_b64`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svdup`

```rust
/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_b8)
#[target_feature(enable = "sve")]
pub fn svdup_n_b8(op: bool) -> svbool_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_b16)
#[target_feature(enable = "sve")]
pub fn svdup_n_b16(op: bool) -> svbool_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_b32)
#[target_feature(enable = "sve")]
pub fn svdup_n_b32(op: bool) -> svbool_t;

/// Broadcast a scalar value
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdup[_n]_b64)
#[target_feature(enable = "sve")]
pub fn svdup_n_b64(op: bool) -> svbool_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L9162).
