# AArch64 NEON `vtbl1`, `vtbl2`, `vtbl3` and `vtbl4`: table look-up in one to four D registers

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vtbl1`

```rust
/// Table look-up
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtbl1_s8)
#[target_feature(enable = "neon")]
pub fn vtbl1_s8(a: int8x8_t, b: int8x8_t) -> int8x8_t;

/// Table look-up
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtbl1_u8)
#[target_feature(enable = "neon")]
pub fn vtbl1_u8(a: uint8x8_t, b: uint8x8_t) -> uint8x8_t;

/// Table look-up
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtbl1_p8)
#[target_feature(enable = "neon")]
pub fn vtbl1_p8(a: poly8x8_t, b: uint8x8_t) -> poly8x8_t;
```

## `vtbl2`

```rust
/// Table look-up
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtbl2_s8)
#[target_feature(enable = "neon")]
pub fn vtbl2_s8(a: int8x8x2_t, b: int8x8_t) -> int8x8_t;

/// Table look-up
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtbl2_u8)
#[target_feature(enable = "neon")]
pub fn vtbl2_u8(a: uint8x8x2_t, b: uint8x8_t) -> uint8x8_t;

/// Table look-up
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtbl2_p8)
#[target_feature(enable = "neon")]
pub fn vtbl2_p8(a: poly8x8x2_t, b: uint8x8_t) -> poly8x8_t;
```

## `vtbl3`

```rust
/// Table look-up
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtbl3_s8)
#[target_feature(enable = "neon")]
pub fn vtbl3_s8(a: int8x8x3_t, b: int8x8_t) -> int8x8_t;

/// Table look-up
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtbl3_u8)
#[target_feature(enable = "neon")]
pub fn vtbl3_u8(a: uint8x8x3_t, b: uint8x8_t) -> uint8x8_t;

/// Table look-up
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtbl3_p8)
#[target_feature(enable = "neon")]
pub fn vtbl3_p8(a: poly8x8x3_t, b: uint8x8_t) -> poly8x8_t;
```

## `vtbl4`

```rust
/// Table look-up
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtbl4_s8)
#[target_feature(enable = "neon")]
pub fn vtbl4_s8(a: int8x8x4_t, b: int8x8_t) -> int8x8_t;

/// Table look-up
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtbl4_u8)
#[target_feature(enable = "neon")]
pub fn vtbl4_u8(a: uint8x8x4_t, b: uint8x8_t) -> uint8x8_t;

/// Table look-up
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vtbl4_p8)
#[target_feature(enable = "neon")]
pub fn vtbl4_p8(a: poly8x8x4_t, b: uint8x8_t) -> poly8x8_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L26139).
