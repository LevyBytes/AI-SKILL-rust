# NEON `vsha1cq_u32`, `vsha1pq_u32`, `vsha1mq_u32`, `vsha1h_u32`, `vsha1su0q_u32` and `vsha1su1q_u32`: SHA-1

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsha1c`

```rust
/// SHA1 hash update accelerator, choose.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsha1cq_u32)
// Stable since 1.72.0
#[target_feature(enable = "sha2")]
pub fn vsha1cq_u32(hash_abcd: uint32x4_t, hash_e: u32, wk: uint32x4_t) -> uint32x4_t;
```

## `vsha1h`

```rust
/// SHA1 fixed rotate.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsha1h_u32)
// Stable since 1.72.0
#[target_feature(enable = "sha2")]
pub fn vsha1h_u32(hash_e: u32) -> u32;
```

## `vsha1m`

```rust
/// SHA1 hash update accelerator, majority
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsha1mq_u32)
// Stable since 1.72.0
#[target_feature(enable = "sha2")]
pub fn vsha1mq_u32(hash_abcd: uint32x4_t, hash_e: u32, wk: uint32x4_t) -> uint32x4_t;
```

## `vsha1p`

```rust
/// SHA1 hash update accelerator, parity
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsha1pq_u32)
// Stable since 1.72.0
#[target_feature(enable = "sha2")]
pub fn vsha1pq_u32(hash_abcd: uint32x4_t, hash_e: u32, wk: uint32x4_t) -> uint32x4_t;
```

## `vsha1su0q`

```rust
/// SHA1 schedule update accelerator, first part.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsha1su0q_u32)
// Stable since 1.72.0
#[target_feature(enable = "sha2")]
pub fn vsha1su0q_u32(w0_3: uint32x4_t, w4_7: uint32x4_t, w8_11: uint32x4_t) -> uint32x4_t;
```

## `vsha1su1q`

```rust
/// SHA1 schedule update accelerator, second part.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsha1su1q_u32)
// Stable since 1.72.0
#[target_feature(enable = "sha2")]
pub fn vsha1su1q_u32(tw0_3: uint32x4_t, w12_15: uint32x4_t) -> uint32x4_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L54595).
