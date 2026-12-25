# AArch64 NEON `vsm3partw1q_u32` and `vsm3partw2q_u32`: SM3 PARTW steps

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsm3partw1q`

```rust
/// SM3PARTW1
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsm3partw1q_u32)
// Nightly-only: `stdarch_neon_sm4`
#[target_feature(enable = "neon,sm4")]
pub fn vsm3partw1q_u32(a: uint32x4_t, b: uint32x4_t, c: uint32x4_t) -> uint32x4_t;
```

## `vsm3partw2q`

```rust
/// SM3PARTW2
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsm3partw2q_u32)
// Nightly-only: `stdarch_neon_sm4`
#[target_feature(enable = "neon,sm4")]
pub fn vsm3partw2q_u32(a: uint32x4_t, b: uint32x4_t, c: uint32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L23740).
