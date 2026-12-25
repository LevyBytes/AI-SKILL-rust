# Arm `__crc32cb`, `__crc32ch` and `__crc32cw`: CRC32-C checksum steps

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `__crc32cb`

```rust
/// CRC32-C single round checksum for bytes (8 bits).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/__crc32cb)
// Stable since 1.80.0
#[target_feature(enable = "crc")]
pub fn __crc32cb(crc: u32, data: u8) -> u32;
```

## `__crc32ch`

```rust
/// CRC32-C single round checksum for bytes (16 bits).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/__crc32ch)
// Stable since 1.80.0
#[target_feature(enable = "crc")]
pub fn __crc32ch(crc: u32, data: u16) -> u32;
```

## `__crc32cw`

```rust
/// CRC32-C single round checksum for bytes (32 bits).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/__crc32cw)
// Stable since 1.80.0
#[target_feature(enable = "crc")]
pub fn __crc32cw(crc: u32, data: u32) -> u32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L54).
