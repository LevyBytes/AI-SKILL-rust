# SVE2: unsigned reciprocal estimate with `svrecpe`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svrecpe`

```rust
/// Reciprocal estimate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrecpe[_u32]_m)
#[target_feature(enable = "sve,sve2")]
pub fn svrecpe_u32_m(inactive: svuint32_t, pg: svbool_t, op: svuint32_t) -> svuint32_t;

/// Reciprocal estimate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrecpe[_u32]_x)
#[target_feature(enable = "sve,sve2")]
pub fn svrecpe_u32_x(pg: svbool_t, op: svuint32_t) -> svuint32_t;

/// Reciprocal estimate
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svrecpe[_u32]_z)
#[target_feature(enable = "sve,sve2")]
pub fn svrecpe_u32_z(pg: svbool_t, op: svuint32_t) -> svuint32_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L16771).
