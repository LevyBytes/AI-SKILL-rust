# Arm `__crc32b`, `__crc32h` and `__crc32w`: CRC32 checksum steps

NEON intrinsics, `std::arch::arm` and `aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `__crc32b`

```rust
/// CRC32 single round checksum for bytes (8 bits).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/__crc32b)
// Stable since 1.80.0
#[target_feature(enable = "crc")]
pub fn __crc32b(crc: u32, data: u8) -> u32;
```

## `__crc32h`

```rust
/// CRC32 single round checksum for bytes (16 bits).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/__crc32h)
// Stable since 1.80.0
#[target_feature(enable = "crc")]
pub fn __crc32h(crc: u32, data: u16) -> u32;
```

## `__crc32w`

```rust
/// CRC32 single round checksum for bytes (32 bits).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/__crc32w)
// Stable since 1.80.0
#[target_feature(enable = "crc")]
pub fn __crc32w(crc: u32, data: u32) -> u32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/generated.rs#L29).
