# SVE: exponential acceleration with `svexpa`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svexpa`

```rust
/// Floating-point exponential accelerator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svexpa[_f32])
#[target_feature(enable = "sve")]
pub fn svexpa_f32(op: svuint32_t) -> svfloat32_t;

/// Floating-point exponential accelerator
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svexpa[_f64])
#[target_feature(enable = "sve")]
pub fn svexpa_f64(op: svuint64_t) -> svfloat64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L10615).
