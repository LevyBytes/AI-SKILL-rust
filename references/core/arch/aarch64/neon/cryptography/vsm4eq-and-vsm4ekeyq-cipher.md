# AArch64 NEON `vsm4eq_u32` and `vsm4ekeyq_u32`: SM4 encryption and key schedule

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsm4e`

```rust
/// SM4 encode
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsm4eq_u32)
// Nightly-only: `stdarch_neon_sm4`
#[target_feature(enable = "neon,sm4")]
pub fn vsm4eq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;
```

## `vsm4ekey`

```rust
/// SM4 key
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsm4ekeyq_u32)
// Nightly-only: `stdarch_neon_sm4`
#[target_feature(enable = "neon,sm4")]
pub fn vsm4ekeyq_u32(a: uint32x4_t, b: uint32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L24075).
