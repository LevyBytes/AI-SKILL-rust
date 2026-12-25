# Arm tuple types `poly8x16x3_t`, `poly8x16x4_t`, `int16x4x2_t` to `int16x4x4_t` and `int16x8x2_t` to `int16x8x4_t`

Vector and register types of `std::arch::arm`. Stable since 1.59.0 unless an entry says otherwise.

## `poly8x16x3_t`, `poly8x16x4_t`, `int16x4x2_t` and 5 more

```rust
/// Arm-specific type containing three `poly8x16_t` vectors.
#[repr(C)]
pub struct poly8x16x3_t(pub poly8x16_t, pub poly8x16_t, pub poly8x16_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `poly8x16_t` vectors.
#[repr(C)]
pub struct poly8x16x4_t(pub poly8x16_t, pub poly8x16_t, pub poly8x16_t, pub poly8x16_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `int16x4_t` vectors.
#[repr(C)]
pub struct int16x4x2_t(pub int16x4_t, pub int16x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `int16x4_t` vectors.
#[repr(C)]
pub struct int16x4x3_t(pub int16x4_t, pub int16x4_t, pub int16x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `int16x4_t` vectors.
#[repr(C)]
pub struct int16x4x4_t(pub int16x4_t, pub int16x4_t, pub int16x4_t, pub int16x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `int16x8_t` vectors.
#[repr(C)]
pub struct int16x8x2_t(pub int16x8_t, pub int16x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `int16x8_t` vectors.
#[repr(C)]
pub struct int16x8x3_t(pub int16x8_t, pub int16x8_t, pub int16x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `int16x8_t` vectors.
#[repr(C)]
pub struct int16x8x4_t(pub int16x8_t, pub int16x8_t, pub int16x8_t, pub int16x8_t);
// Implements Copy, Clone, Debug
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/mod.rs#L329).
