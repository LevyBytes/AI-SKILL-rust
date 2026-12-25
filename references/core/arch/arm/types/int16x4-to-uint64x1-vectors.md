# Arm types `int16x4_t`, `uint16x4_t`, `poly16x4_t`, `int32x2_t`, `uint32x2_t`, `float32x2_t`, `int64x1_t` and `uint64x1_t`

Vector and register types of `std::arch::arm`. Stable since 1.59.0 unless an entry says otherwise.

## `int16x4_t`, `uint16x4_t`, `poly16x4_t` and 5 more

```rust
/// Arm-specific 64-bit wide vector of four packed `i16`.
#[repr(simd)]
pub struct int16x4_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 64-bit wide vector of four packed `u16`.
#[repr(simd)]
pub struct uint16x4_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 64-bit wide vector of four packed `p16`.
#[repr(simd)]
pub struct poly16x4_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 64-bit wide vector of two packed `i32`.
#[repr(simd)]
pub struct int32x2_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 64-bit wide vector of two packed `u32`.
#[repr(simd)]
pub struct uint32x2_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 64-bit wide vector of two packed `f32`.
#[repr(simd)]
pub struct float32x2_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 64-bit wide vector of one packed `i64`.
#[repr(simd)]
pub struct int64x1_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 64-bit wide vector of one packed `u64`.
#[repr(simd)]
pub struct uint64x1_t(/* private fields */);
// Implements Copy, Clone, Debug
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/mod.rs#L51).
