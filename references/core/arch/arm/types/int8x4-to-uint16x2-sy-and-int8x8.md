# Arm types `int8x4_t`, `uint8x4_t`, `int16x2_t`, `uint16x2_t`, barrier scope `SY`, `int8x8_t`, `uint8x8_t` and `poly8x8_t`

Vector and register types of `std::arch::arm`. Stable since 1.59.0 unless an entry says otherwise.

## `int8x4_t`, `uint8x4_t`, `int16x2_t` and 5 more

```rust
/// ARM-specific vector of four packed `i8` packed into a 32-bit integer.
// Nightly-only: `stdarch_arm_dsp`
pub type int8x4_t = i32;

/// ARM-specific vector of four packed `u8` packed into a 32-bit integer.
// Nightly-only: `stdarch_arm_dsp`
pub type uint8x4_t = u32;

/// ARM-specific vector of two packed `i16` packed into a 32-bit integer.
// Nightly-only: `stdarch_arm_dsp`
pub type int16x2_t = i32;

/// ARM-specific vector of two packed `u16` packed into a 32-bit integer.
// Nightly-only: `stdarch_arm_dsp`
pub type uint16x2_t = u32;

/// Full system is the required shareability domain, reads and writes are the
/// required access types
// Nightly-only: `stdarch_arm_barrier`
pub struct SY;

/// Arm-specific 64-bit wide vector of eight packed `i8`.
#[repr(simd)]
pub struct int8x8_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 64-bit wide vector of eight packed `u8`.
#[repr(simd)]
pub struct uint8x8_t(/* private fields */);
// Implements Copy, Clone, Debug

/// Arm-specific 64-bit wide polynomial vector of eight packed `p8`.
#[repr(simd)]
pub struct poly8x8_t(/* private fields */);
// Implements Copy, Clone, Debug
```

Source: [`simd32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm/simd32.rs#L73).
