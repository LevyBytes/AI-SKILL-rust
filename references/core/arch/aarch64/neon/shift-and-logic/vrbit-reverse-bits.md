# AArch64 NEON `vrbit` and `vrbitq`: reversing the bits of each byte

AArch64 NEON intrinsics, `std::arch::aarch64`. Stable since 1.59.0 unless an entry says otherwise.

## `vrbit`

```rust
/// Reverse bit order
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrbit_s8)
#[target_feature(enable = "neon")]
pub fn vrbit_s8(a: int8x8_t) -> int8x8_t;

/// Reverse bit order
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrbitq_s8)
#[target_feature(enable = "neon")]
pub fn vrbitq_s8(a: int8x16_t) -> int8x16_t;

/// Reverse bit order
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrbit_u8)
#[target_feature(enable = "neon")]
pub fn vrbit_u8(a: uint8x8_t) -> uint8x8_t;

/// Reverse bit order
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrbitq_u8)
#[target_feature(enable = "neon")]
pub fn vrbitq_u8(a: uint8x16_t) -> uint8x16_t;

/// Reverse bit order
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrbit_p8)
#[target_feature(enable = "neon")]
pub fn vrbit_p8(a: poly8x8_t) -> poly8x8_t;

/// Reverse bit order
/// [Arm's documentation](https://developer.arm.com/architectures/instruction-sets/intrinsics/vrbitq_p8)
#[target_feature(enable = "neon")]
pub fn vrbitq_p8(a: poly8x16_t) -> poly8x16_t;
```

Source: [`generated.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/generated.rs#L20930).
