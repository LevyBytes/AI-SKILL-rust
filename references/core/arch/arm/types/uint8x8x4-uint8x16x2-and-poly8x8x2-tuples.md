# Arm tuple types `uint8x8x4_t`, `uint8x16x2_t` to `uint8x16x4_t`, `poly8x8x2_t` to `poly8x8x4_t` and `poly8x16x2_t`

Vector and register types of `std::arch::arm`. Stable since 1.59.0 unless an entry says otherwise.

## `uint8x8x4_t`, `uint8x16x2_t`, `uint8x16x3_t` and 5 more

```rust
/// Arm-specific type containing four `uint8x8_t` vectors.
#[repr(C)]
pub struct uint8x8x4_t(pub uint8x8_t, pub uint8x8_t, pub uint8x8_t, pub uint8x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `uint8x16_t` vectors.
#[repr(C)]
pub struct uint8x16x2_t(pub uint8x16_t, pub uint8x16_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `uint8x16_t` vectors.
#[repr(C)]
pub struct uint8x16x3_t(pub uint8x16_t, pub uint8x16_t, pub uint8x16_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `uint8x16_t` vectors.
#[repr(C)]
pub struct uint8x16x4_t(pub uint8x16_t, pub uint8x16_t, pub uint8x16_t, pub uint8x16_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `poly8x8_t` vectors.
#[repr(C)]
pub struct poly8x8x2_t(pub poly8x8_t, pub poly8x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `poly8x8_t` vectors.
#[repr(C)]
pub struct poly8x8x3_t(pub poly8x8_t, pub poly8x8_t, pub poly8x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `poly8x8_t` vectors.
#[repr(C)]
pub struct poly8x8x4_t(pub poly8x8_t, pub poly8x8_t, pub poly8x8_t, pub poly8x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `poly8x16_t` vectors.
#[repr(C)]
pub struct poly8x16x2_t(pub poly8x16_t, pub poly8x16_t);
// Implements Copy, Clone, Debug
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/mod.rs#L225).
