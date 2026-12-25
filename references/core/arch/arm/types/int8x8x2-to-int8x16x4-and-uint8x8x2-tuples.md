# Arm tuple types `int8x8x2_t` to `int8x16x4_t`, `uint8x8x2_t` and `uint8x8x3_t`

Vector and register types of `std::arch::arm`. Stable since 1.59.0 unless an entry says otherwise.

## `int8x8x2_t`, `int8x8x3_t`, `int8x8x4_t` and 5 more

```rust
/// Arm-specific type containing two `int8x8_t` vectors.
#[repr(C)]
pub struct int8x8x2_t(pub int8x8_t, pub int8x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `int8x8_t` vectors.
#[repr(C)]
pub struct int8x8x3_t(pub int8x8_t, pub int8x8_t, pub int8x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `int8x8_t` vectors.
#[repr(C)]
pub struct int8x8x4_t(pub int8x8_t, pub int8x8_t, pub int8x8_t, pub int8x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `int8x16_t` vectors.
#[repr(C)]
pub struct int8x16x2_t(pub int8x16_t, pub int8x16_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `int8x16_t` vectors.
#[repr(C)]
pub struct int8x16x3_t(pub int8x16_t, pub int8x16_t, pub int8x16_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `int8x16_t` vectors.
#[repr(C)]
pub struct int8x16x4_t(pub int8x16_t, pub int8x16_t, pub int8x16_t, pub int8x16_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `uint8x8_t` vectors.
#[repr(C)]
pub struct uint8x8x2_t(pub uint8x8_t, pub uint8x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `uint8x8_t` vectors.
#[repr(C)]
pub struct uint8x8x3_t(pub uint8x8_t, pub uint8x8_t, pub uint8x8_t);
// Implements Copy, Clone, Debug
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/mod.rs#L127).
