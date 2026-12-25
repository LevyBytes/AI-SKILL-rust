# Arm tuple types `int32x4x3_t`, `int32x4x4_t`, `uint32x2x2_t` to `uint32x2x4_t` and `uint32x4x2_t` to `uint32x4x4_t`

Vector and register types of `std::arch::arm`. Stable since 1.59.0 unless an entry says otherwise.

## `int32x4x3_t`, `int32x4x4_t`, `uint32x2x2_t` and 5 more

```rust
/// Arm-specific type containing three `int32x4_t` vectors.
#[repr(C)]
pub struct int32x4x3_t(pub int32x4_t, pub int32x4_t, pub int32x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `int32x4_t` vectors.
#[repr(C)]
pub struct int32x4x4_t(pub int32x4_t, pub int32x4_t, pub int32x4_t, pub int32x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `uint32x2_t` vectors.
#[repr(C)]
pub struct uint32x2x2_t(pub uint32x2_t, pub uint32x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `uint32x2_t` vectors.
#[repr(C)]
pub struct uint32x2x3_t(pub uint32x2_t, pub uint32x2_t, pub uint32x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `uint32x2_t` vectors.
#[repr(C)]
pub struct uint32x2x4_t(pub uint32x2_t, pub uint32x2_t, pub uint32x2_t, pub uint32x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `uint32x4_t` vectors.
#[repr(C)]
pub struct uint32x4x2_t(pub uint32x4_t, pub uint32x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `uint32x4_t` vectors.
#[repr(C)]
pub struct uint32x4x3_t(pub uint32x4_t, pub uint32x4_t, pub uint32x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `uint32x4_t` vectors.
#[repr(C)]
pub struct uint32x4x4_t(pub uint32x4_t, pub uint32x4_t, pub uint32x4_t, pub uint32x4_t);
// Implements Copy, Clone, Debug
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/mod.rs#L650).
