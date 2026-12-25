# Arm tuple types `poly16x4x4_t`, `poly16x8x2_t` to `poly16x8x4_t`, `int32x2x2_t` to `int32x2x4_t` and `int32x4x2_t`

Vector and register types of `std::arch::arm`. Stable since 1.59.0 unless an entry says otherwise.

## `poly16x4x4_t`, `poly16x8x2_t`, `poly16x8x3_t` and 5 more

```rust
/// Arm-specific type containing four `poly16x4_t` vectors.
#[repr(C)]
pub struct poly16x4x4_t(pub poly16x4_t, pub poly16x4_t, pub poly16x4_t, pub poly16x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `poly16x8_t` vectors.
#[repr(C)]
pub struct poly16x8x2_t(pub poly16x8_t, pub poly16x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `poly16x8_t` vectors.
#[repr(C)]
pub struct poly16x8x3_t(pub poly16x8_t, pub poly16x8_t, pub poly16x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `poly16x8_t` vectors.
#[repr(C)]
pub struct poly16x8x4_t(pub poly16x8_t, pub poly16x8_t, pub poly16x8_t, pub poly16x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `int32x2_t` vectors.
#[repr(C)]
pub struct int32x2x2_t(pub int32x2_t, pub int32x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `int32x2_t` vectors.
#[repr(C)]
pub struct int32x2x3_t(pub int32x2_t, pub int32x2_t, pub int32x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `int32x2_t` vectors.
#[repr(C)]
pub struct int32x2x4_t(pub int32x2_t, pub int32x2_t, pub int32x2_t, pub int32x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `int32x4_t` vectors.
#[repr(C)]
pub struct int32x4x2_t(pub int32x4_t, pub int32x4_t);
// Implements Copy, Clone, Debug
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/mod.rs#L541).
