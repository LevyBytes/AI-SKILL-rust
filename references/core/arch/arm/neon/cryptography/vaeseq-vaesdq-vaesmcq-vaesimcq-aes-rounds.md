# NEON `vaeseq_u8`, `vaesdq_u8`, `vaesmcq_u8` and `vaesimcq_u8`: AES rounds

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vaese`

```rust
/// AES single round encryption.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaeseq_u8)
// Stable since 1.72.0
#[target_feature(enable = "aes")]
pub fn vaeseq_u8(data: uint8x16_t, key: uint8x16_t) -> uint8x16_t;
```

## `vaesmc`

```rust
/// AES mix columns.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaesmcq_u8)
// Stable since 1.72.0
#[target_feature(enable = "aes")]
pub fn vaesmcq_u8(data: uint8x16_t) -> uint8x16_t;
```

## `vaesd`

```rust
/// AES single round encryption.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaesdq_u8)
// Stable since 1.72.0
#[target_feature(enable = "aes")]
pub fn vaesdq_u8(data: uint8x16_t, key: uint8x16_t) -> uint8x16_t;
```

## `vaesimc`

```rust
/// AES inverse mix columns.
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vaesimcq_u8)
// Stable since 1.72.0
#[target_feature(enable = "aes")]
pub fn vaesimcq_u8(data: uint8x16_t) -> uint8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L3238).
