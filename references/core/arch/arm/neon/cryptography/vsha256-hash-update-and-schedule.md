# NEON `vsha256hq_u32`, `vsha256h2q_u32`, `vsha256su0q_u32` and `vsha256su1q_u32`: SHA-256

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsha256h`

```rust
/// SHA1 schedule update accelerator, first part.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsha256hq_u32)
// Stable since 1.72.0
#[target_feature(enable = "sha2")]
pub fn vsha256hq_u32(
    hash_abcd: uint32x4_t,
    hash_efgh: uint32x4_t,
    wk: uint32x4_t,
) -> uint32x4_t;
```

## `vsha256h2q`

```rust
/// SHA1 schedule update accelerator, upper part.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsha256h2q_u32)
// Stable since 1.72.0
#[target_feature(enable = "sha2")]
pub fn vsha256h2q_u32(
    hash_abcd: uint32x4_t,
    hash_efgh: uint32x4_t,
    wk: uint32x4_t,
) -> uint32x4_t;
```

## `vsha256su0q`

```rust
/// SHA256 schedule update accelerator, first part.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsha256su0q_u32)
// Stable since 1.72.0
#[target_feature(enable = "sha2")]
pub fn vsha256su0q_u32(w0_3: uint32x4_t, w4_7: uint32x4_t) -> uint32x4_t;
```

## `vsha256su1q`

```rust
/// SHA256 schedule update accelerator, second part.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsha256su1q_u32)
// Stable since 1.72.0
#[target_feature(enable = "sha2")]
pub fn vsha256su1q_u32(
    tw0_3: uint32x4_t,
    w8_11: uint32x4_t,
    w12_15: uint32x4_t,
) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L54972).
