# SVE2: AES rounds with `svaese`, `svaesmc`, `svaesd` and `svaesimc`

SVE2 intrinsics, `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve`.

## `svaese`

```rust
/// AES single round encryption
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaese[_u8])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svaese_u8(op1: svuint8_t, op2: svuint8_t) -> svuint8_t;
```

## `svaesmc`

```rust
/// AES mix columns
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaesmc[_u8])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svaesmc_u8(op: svuint8_t) -> svuint8_t;
```

## `svaesd`

```rust
/// AES single round decryption
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaesd[_u8])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svaesd_u8(op1: svuint8_t, op2: svuint8_t) -> svuint8_t;
```

## `svaesimc`

```rust
/// AES inverse mix columns
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/svaesimc[_u8])
#[target_feature(enable = "sve,sve2,sve2-aes")]
pub fn svaesimc_u8(op: svuint8_t) -> svuint8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve2/generated.rs#L2059).
