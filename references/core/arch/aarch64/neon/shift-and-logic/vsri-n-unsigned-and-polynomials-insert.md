# AArch64 NEON `vsri_n` for unsigned integers and polynomials: shift right and insert

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vsri`

```rust
/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsri_n_u8)
#[target_feature(enable = "neon")]
pub fn vsri_n_u8(a: uint8x8_t, b: uint8x8_t, const N: i32) -> uint8x8_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsriq_n_u8)
#[target_feature(enable = "neon")]
pub fn vsriq_n_u8(a: uint8x16_t, b: uint8x16_t, const N: i32) -> uint8x16_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsri_n_u16)
#[target_feature(enable = "neon")]
pub fn vsri_n_u16(a: uint16x4_t, b: uint16x4_t, const N: i32) -> uint16x4_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsriq_n_u16)
#[target_feature(enable = "neon")]
pub fn vsriq_n_u16(a: uint16x8_t, b: uint16x8_t, const N: i32) -> uint16x8_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsri_n_u32)
#[target_feature(enable = "neon")]
pub fn vsri_n_u32(a: uint32x2_t, b: uint32x2_t, const N: i32) -> uint32x2_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsriq_n_u32)
#[target_feature(enable = "neon")]
pub fn vsriq_n_u32(a: uint32x4_t, b: uint32x4_t, const N: i32) -> uint32x4_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsri_n_u64)
#[target_feature(enable = "neon")]
pub fn vsri_n_u64(a: uint64x1_t, b: uint64x1_t, const N: i32) -> uint64x1_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsriq_n_u64)
#[target_feature(enable = "neon")]
pub fn vsriq_n_u64(a: uint64x2_t, b: uint64x2_t, const N: i32) -> uint64x2_t;
```

```rust
/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsri_n_p8)
#[target_feature(enable = "neon")]
pub fn vsri_n_p8(a: poly8x8_t, b: poly8x8_t, const N: i32) -> poly8x8_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsriq_n_p8)
#[target_feature(enable = "neon")]
pub fn vsriq_n_p8(a: poly8x16_t, b: poly8x16_t, const N: i32) -> poly8x16_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsri_n_p16)
#[target_feature(enable = "neon")]
pub fn vsri_n_p16(a: poly16x4_t, b: poly16x4_t, const N: i32) -> poly16x4_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsriq_n_p16)
#[target_feature(enable = "neon")]
pub fn vsriq_n_p16(a: poly16x8_t, b: poly16x8_t, const N: i32) -> poly16x8_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsri_n_p64)
#[target_feature(enable = "neon,aes")]
pub fn vsri_n_p64(a: poly64x1_t, b: poly64x1_t, const N: i32) -> poly64x1_t;

/// Shift Right and Insert (immediate)
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vsriq_n_p64)
#[target_feature(enable = "neon,aes")]
pub fn vsriq_n_p64(a: poly64x2_t, b: poly64x2_t, const N: i32) -> poly64x2_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L24446).
