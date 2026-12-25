# Arm tuple types `float32x2x2_t` to `float32x2x4_t`, `float32x4x2_t` to `float32x4x4_t`, `int64x1x2_t` and `int64x1x3_t`

Vector and register types of `std::arch::arm`. Stable since 1.59.0 unless an entry says otherwise.

## `float32x2x2_t`, `float32x2x3_t`, `float32x2x4_t` and 5 more

```rust
/// Arm-specific type containing two `float32x2_t` vectors.
#[repr(C)]
pub struct float32x2x2_t(pub float32x2_t, pub float32x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `float32x2_t` vectors.
#[repr(C)]
pub struct float32x2x3_t(pub float32x2_t, pub float32x2_t, pub float32x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `float32x2_t` vectors.
#[repr(C)]
pub struct float32x2x4_t(pub float32x2_t, pub float32x2_t, pub float32x2_t, pub float32x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `float32x4_t` vectors.
#[repr(C)]
pub struct float32x4x2_t(pub float32x4_t, pub float32x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `float32x4_t` vectors.
#[repr(C)]
pub struct float32x4x3_t(pub float32x4_t, pub float32x4_t, pub float32x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `float32x4_t` vectors.
#[repr(C)]
pub struct float32x4x4_t(pub float32x4_t, pub float32x4_t, pub float32x4_t, pub float32x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `int64x1_t` vectors.
#[repr(C)]
pub struct int64x1x2_t(pub int64x1_t, pub int64x1_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `int64x1_t` vectors.
#[repr(C)]
pub struct int64x1x3_t(pub int64x1_t, pub int64x1_t, pub int64x1_t);
// Implements Copy, Clone, Debug
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/mod.rs#L847).
