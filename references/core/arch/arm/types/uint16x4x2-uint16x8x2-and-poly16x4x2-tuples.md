# Arm tuple types `uint16x4x2_t` to `uint16x4x4_t`, `uint16x8x2_t` to `uint16x8x4_t`, `poly16x4x2_t` and `poly16x4x3_t`

Vector and register types of `std::arch::arm`. Stable since 1.59.0 unless an entry says otherwise.

## `uint16x4x2_t`, `uint16x4x3_t`, `uint16x4x4_t` and 5 more

```rust
/// Arm-specific type containing two `uint16x4_t` vectors.
#[repr(C)]
pub struct uint16x4x2_t(pub uint16x4_t, pub uint16x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `uint16x4_t` vectors.
#[repr(C)]
pub struct uint16x4x3_t(pub uint16x4_t, pub uint16x4_t, pub uint16x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `uint16x4_t` vectors.
#[repr(C)]
pub struct uint16x4x4_t(pub uint16x4_t, pub uint16x4_t, pub uint16x4_t, pub uint16x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `uint16x8_t` vectors.
#[repr(C)]
pub struct uint16x8x2_t(pub uint16x8_t, pub uint16x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `uint16x8_t` vectors.
#[repr(C)]
pub struct uint16x8x3_t(pub uint16x8_t, pub uint16x8_t, pub uint16x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `uint16x8_t` vectors.
#[repr(C)]
pub struct uint16x8x4_t(pub uint16x8_t, pub uint16x8_t, pub uint16x8_t, pub uint16x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `poly16x4_t` vectors.
#[repr(C)]
pub struct poly16x4x2_t(pub poly16x4_t, pub poly16x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `poly16x4_t` vectors.
#[repr(C)]
pub struct poly16x4x3_t(pub poly16x4_t, pub poly16x4_t, pub poly16x4_t);
// Implements Copy, Clone, Debug
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/mod.rs#L433).
