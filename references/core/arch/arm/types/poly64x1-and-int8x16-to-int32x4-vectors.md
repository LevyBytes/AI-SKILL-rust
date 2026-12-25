# Arm types `poly64x1_t`, `int8x16_t`, `uint8x16_t`, `poly8x16_t`, `int16x8_t`, `uint16x8_t`, `poly16x8_t` and `int32x4_t`

Vector and register types of `std::arch::arm`. Stable since 1.59.0 unless an entry says otherwise.

## `poly64x1_t`, `int8x16_t`, `uint8x16_t` and 5 more

```rust
/// Arm-specific 64-bit wide vector of one packed `p64`.
#[repr(simd)]
pub struct poly64x1_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 128-bit wide vector of sixteen packed `i8`.
#[repr(simd)]
pub struct int8x16_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 128-bit wide vector of sixteen packed `u8`.
#[repr(simd)]
pub struct uint8x16_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 128-bit wide vector of sixteen packed `p8`.
#[repr(simd)]
pub struct poly8x16_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 128-bit wide vector of eight packed `i16`.
#[repr(simd)]
pub struct int16x8_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 128-bit wide vector of eight packed `u16`.
#[repr(simd)]
pub struct uint16x8_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 128-bit wide vector of eight packed `p16`.
#[repr(simd)]
pub struct poly16x8_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 128-bit wide vector of four packed `i32`.
#[repr(simd)]
pub struct int32x4_t(/* private fields */);
// Implements Copy, Clone, Debug
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/mod.rs#L51).
