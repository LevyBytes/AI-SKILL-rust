# Arm types `uint32x4_t`, `float32x4_t`, `int64x2_t`, `uint64x2_t`, `poly64x2_t`, `float16x4_t` and `float16x8_t`

Vector and register types of `std::arch::arm`. Stable since 1.59.0 unless an entry says otherwise.

## `uint32x4_t`, `float32x4_t`, `int64x2_t` and 4 more

```rust
/// Arm-specific 128-bit wide vector of four packed `u32`.
#[repr(simd)]
pub struct uint32x4_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 128-bit wide vector of four packed `f32`.
#[repr(simd)]
pub struct float32x4_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 128-bit wide vector of two packed `i64`.
#[repr(simd)]
pub struct int64x2_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 128-bit wide vector of two packed `u64`.
#[repr(simd)]
pub struct uint64x2_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 128-bit wide vector of two packed `p64`.
#[repr(simd)]
pub struct poly64x2_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 64-bit wide vector of four packed `f16`.
// Stable since 1.94.0
#[repr(simd)]
pub struct float16x4_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 128-bit wide vector of eight packed `f16`.
// Stable since 1.94.0
#[repr(simd)]
pub struct float16x8_t(/* private fields */);
// Implements Copy, Clone, Debug
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/mod.rs#L51).
