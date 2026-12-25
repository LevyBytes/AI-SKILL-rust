# AArch64 NEON `vsm3ss1q_u32`, `vsm3tt1aq_u32`, `vsm3tt1bq_u32`, `vsm3tt2aq_u32` and `vsm3tt2bq_u32`: SM3 SS and TT steps

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsm3ss1q`

```rust
/// SM3SS1
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsm3ss1q_u32)
// Nightly-only: `stdarch_neon_sm4`
#[target_feature(enable = "neon,sm4")]
pub fn vsm3ss1q_u32(a: uint32x4_t, b: uint32x4_t, c: uint32x4_t) -> uint32x4_t;
```

## `vsm3tt1a`

```rust
/// SM3TT1A
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsm3tt1aq_u32)
// Nightly-only: `stdarch_neon_sm4`
#[target_feature(enable = "neon,sm4")]
pub fn vsm3tt1aq_u32(
    a: uint32x4_t,
    b: uint32x4_t,
    c: uint32x4_t,
    const IMM2: i32,
) -> uint32x4_t;
```

## `vsm3tt1b`

```rust
/// SM3TT1B
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsm3tt1bq_u32)
// Nightly-only: `stdarch_neon_sm4`
#[target_feature(enable = "neon,sm4")]
pub fn vsm3tt1bq_u32(
    a: uint32x4_t,
    b: uint32x4_t,
    c: uint32x4_t,
    const IMM2: i32,
) -> uint32x4_t;
```

## `vsm3tt2a`

```rust
/// SM3TT2A
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsm3tt2aq_u32)
// Nightly-only: `stdarch_neon_sm4`
#[target_feature(enable = "neon,sm4")]
pub fn vsm3tt2aq_u32(
    a: uint32x4_t,
    b: uint32x4_t,
    c: uint32x4_t,
    const IMM2: i32,
) -> uint32x4_t;
```

## `vsm3tt2b`

```rust
/// SM3TT2B
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsm3tt2bq_u32)
// Nightly-only: `stdarch_neon_sm4`
#[target_feature(enable = "neon,sm4")]
pub fn vsm3tt2bq_u32(
    a: uint32x4_t,
    b: uint32x4_t,
    c: uint32x4_t,
    const IMM2: i32,
) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L23820).
