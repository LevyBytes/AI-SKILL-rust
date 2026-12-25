# AArch64 `__crc32d` and `__crc32cd`: CRC32 of 64 bits

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `__crc32d`

```rust
/// CRC32 single round checksum for quad words (64 bits).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/__crc32d)
// Stable since 1.80.0
#[target_feature(enable = "crc")]
pub fn __crc32d(crc: u32, data: u64) -> u32;
```

## `__crc32cd`

```rust
/// CRC32-C single round checksum for quad words (64 bits).
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/__crc32cd)
// Stable since 1.80.0
#[target_feature(enable = "crc")]
pub fn __crc32cd(crc: u32, data: u64) -> u32;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L37).
