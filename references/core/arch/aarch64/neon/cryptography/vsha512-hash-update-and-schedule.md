# AArch64 NEON `vsha512hq_u64`, `vsha512h2q_u64`, `vsha512su0q_u64` and `vsha512su1q_u64`: SHA-512

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsha512h`

```rust
/// SHA512 hash update part 1
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsha512hq_u64)
// Stable since 1.79.0
#[target_feature(enable = "neon,sha3")]
pub fn vsha512hq_u64(a: uint64x2_t, b: uint64x2_t, c: uint64x2_t) -> uint64x2_t;
```

## `vsha512h2q`

```rust
/// SHA512 hash update part 2
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsha512h2q_u64)
// Stable since 1.79.0
#[target_feature(enable = "neon,sha3")]
pub fn vsha512h2q_u64(a: uint64x2_t, b: uint64x2_t, c: uint64x2_t) -> uint64x2_t;
```

## `vsha512su0q`

```rust
/// SHA512 schedule update 0
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsha512su0q_u64)
// Stable since 1.79.0
#[target_feature(enable = "neon,sha3")]
pub fn vsha512su0q_u64(a: uint64x2_t, b: uint64x2_t) -> uint64x2_t;
```

## `vsha512su1q`

```rust
/// SHA512 schedule update 1
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsha512su1q_u64)
// Stable since 1.79.0
#[target_feature(enable = "neon,sha3")]
pub fn vsha512su1q_u64(a: uint64x2_t, b: uint64x2_t, c: uint64x2_t) -> uint64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L23145).
