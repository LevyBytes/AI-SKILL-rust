# SVE: broadcasting a quadword of floats with `svdupq_lane` and `svdupq_n`

SVE intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svdupq`

```rust
/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq_lane[_f32])
#[target_feature(enable = "sve")]
pub fn svdupq_lane_f32(data: svfloat32_t, index: u64) -> svfloat32_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq_lane[_f64])
#[target_feature(enable = "sve")]
pub fn svdupq_lane_f64(data: svfloat64_t, index: u64) -> svfloat64_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq[_n]_f32)
#[target_feature(enable = "sve")]
pub fn svdupq_n_f32(x0: f32, x1: f32, x2: f32, x3: f32) -> svfloat32_t;

/// Broadcast a quadword of scalars
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svdupq[_n]_f64)
#[target_feature(enable = "sve")]
pub fn svdupq_n_f64(x0: f64, x1: f64) -> svfloat64_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/generated.rs#L9625).
